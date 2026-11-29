#!/usr/bin/env python3
"""Conservative filesystem installer for SKick Agent Skills.

The installer is manifest-driven and future-friendly. It installs only into
filesystem paths that the release manifest explicitly declares. Managed web
products remain UI-driven. Unknown runtimes can use --target agents when the
host documents the shared .agents/skills convention, or --destination for an
explicit user-approved skill root.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path

REPO_EXCLUDES = {
    ".git",
    ".github",
    "dist",
    "releases",
    "release-artifacts",
    "__pycache__",
    ".cursor",
    ".claude",
    ".agents",
    ".codex",
    ".windsurf",
    ".dsh",
    ".pi",
    ".openhands",
    ".opencode",
    ".gemini",
}
FILE_EXCLUDES = {".DS_Store"}


def load_manifest(source: Path) -> dict:
    p = source / "INSTALLATION_MANIFEST.json"
    if not (source / "SKILL.md").is_file():
        raise SystemExit(f"Invalid SKick source: {source}")
    if p.is_file():
        return json.loads(p.read_text(encoding="utf-8"))
    return {
        "package": {"name": "skick", "version": "1.3.0"},
        "platforms": {
            "cursor": {"project_paths": [".cursor/skills/skick/"], "user_paths": ["~/.cursor/skills/skick/"]},
            "claude-code": {"project_paths": [".claude/skills/skick/"], "user_paths": ["~/.claude/skills/skick/"]},
            "opencode": {"project_paths": [".opencode/skills/skick/"], "user_paths": ["~/.config/opencode/skills/skick/"]},
            "windsurf": {"project_paths": [".windsurf/skills/skick/"], "user_paths": ["~/.codeium/windsurf/skills/skick/"]},
            "codex": {"project_paths": [".agents/skills/skick/"], "user_paths": ["~/.agents/skills/skick/"]},
            "agents": {"project_paths": [".agents/skills/skick/"], "user_paths": ["~/.agents/skills/skick/"]},
        }
    }


def filesystem_targets(manifest: dict) -> dict[str, dict]:
    result = {}
    for pid, item in manifest.get("platforms", {}).items():
        if item.get("project_paths") or item.get("user_paths"):
            result[pid] = item
    result["agents"] = {
        "status": "SHARED_STANDARD_WHEN_SUPPORTED",
        "project_paths": [".agents/skills/skick/"],
        "user_paths": ["~/.agents/skills/skick/"],
        "preferred_install": "Shared Agent Skills root; use only when the active host documents/scans it.",
    }
    return result


def expand_path(raw: str, project: Path, scope: str) -> Path:
    expanded = os.path.expandvars(os.path.expanduser(raw))
    p = Path(expanded)
    if scope == "project" and not p.is_absolute():
        return (project / p).resolve()
    return p.resolve()


def detect_candidates(project: Path) -> list[str]:
    # Keep auto-detection intentionally conservative; .github alone is not a Copilot signal.
    markers = {
        "claude-code": [".claude"], "cursor": [".cursor"], "opencode": [".opencode"],
        "browsercode": [".bcode"], "qwen": [".qwen"], "kimi": [".kimi-code"],
        "mimo": [".mimocode"], "cline": [".cline"], "roo-code": [".roo"],
        "windsurf": [".windsurf"], "trae": [".trae"], "continue": [".continue"],
        "goose": [".goose"], "kiro-cli": [".kiro"], "junie": [".junie"],
        "openhands": [".openhands"], "augment": [".augment"],
        "kilo-code": [".kilo"], "qoder": [".qoder"], "pi": [".pi"],
        "mux": [".mux"], "iflow-cli": [".iflow"], "mcpjam": [".mcpjam"],
        "zencoder": [".zencoder"], "mistral": [".vibe"], "grok": [".grok"],
        "deepcode": [".deepcode"], "zcode": [".zcode"], "gemini-cli": [".gemini"],
        "factory-droid": [".factory"], "crush": [".crush"],
    }
    commands = {
        "codex": ["codex"], "claude-code": ["claude"], "gemini-cli": ["gemini"],
        "opencode": ["opencode"], "browsercode": ["bcode"], "qwen": ["qwen", "qwen-code"],
        "kimi": ["kimi", "kimi-code"], "mimo": ["mimo"], "goose": ["goose"],
        "mistral": ["vibe"], "warp": ["warp"], "factory-droid": ["droid"],
        "crush": ["crush"],
    }
    found = {k for k, ms in markers.items() if any((project / m).exists() for m in ms)}
    for runtime, executables in commands.items():
        if any(shutil.which(command) for command in executables):
            found.add(runtime)
    return sorted(found)


def _assert_no_source_symlinks(source: Path) -> None:
    symlinks = [path for path in source.rglob("*") if path.is_symlink()]
    if symlinks:
        preview = ", ".join(str(path.relative_to(source)) for path in symlinks[:5])
        raise SystemExit(f"Refusing SKick source containing symlinks: {preview}")


def _assert_manifest_destination_contained(destination: Path, project: Path, scope: str) -> None:
    if scope != "project":
        return
    try:
        destination.relative_to(project)
    except ValueError as exc:
        raise SystemExit(
            f"Refusing project install path that escapes project after resolution: {destination}"
        ) from exc


def _refuse_unsafe_destination(source: Path, project: Path, destination: Path, *, scope: str) -> None:
    source = source.resolve(strict=True)
    project = project.resolve(strict=False)
    destination = destination.resolve(strict=False)
    protected = {Path("/").resolve(), Path.home().resolve(), source, project}
    if destination in protected or destination in source.parents:
        raise SystemExit(f"Refusing unsafe source/destination overlap: {destination}")
    if scope == "project" and (destination == project or destination in project.parents):
        raise SystemExit(f"Refusing destination that contains the project: {destination}")
    if destination.name != "skick":
        raise SystemExit(f"Refusing install destination not named 'skick': {destination}")


def _refuse_symlink_destination(raw_destination: Path) -> None:
    for part in (raw_destination.absolute(), *raw_destination.absolute().parents):
        if part.is_symlink():
            raise SystemExit(f"Refusing potential symlink escape in destination component: {part}")


def _assert_existing_skick(path: Path) -> None:
    if path.is_symlink() or not path.is_dir():
        raise SystemExit(f"Refusing overwrite of non-directory or symlink: {path}")
    marker = path / "SKILL.md"
    version = path / "VERSION"
    if not marker.is_file() or marker.is_symlink() or not version.is_file() or version.is_symlink():
        raise SystemExit(f"Refusing overwrite of non-SKick directory: {path}")
    content = marker.read_text(encoding="utf-8")[:2000]
    if "name: skick" not in content.lower() and "skick" not in content[:120].lower():
        # Historical v1.0/v1.1 installations could have legacy entrypoint text.
        # Permit their explicit, backup-preserving migration, but not arbitrary files.
        legacy_version = version.read_text(encoding="utf-8").strip()
        if not (path.name == "skick" and re.fullmatch(r"1\.[01](?:\.0)?", legacy_version)):
            raise SystemExit(f"Refusing overwrite: expected SKick identity not found in {marker}")


def _publish_install(source: Path, destination: Path, *, force: bool, no_backup: bool,
                     log) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".skick-install-stage-", dir=destination.parent))
    stage.rmdir()
    backup = None
    installed = False
    try:
        # Copy is staged before moving/removing any previous installation.
        shutil.copytree(source, stage, ignore=ignore, symlinks=False)
        _refuse_symlink_destination(destination)
        if destination.exists() or destination.is_symlink():
            if not force:
                raise SystemExit(f"Destination already exists: {destination}; pass --force after review")
            _assert_existing_skick(destination)
            if no_backup:
                backup = Path(tempfile.mkdtemp(prefix=".skick-replace-backup-", dir=destination.parent))
                backup.rmdir()
            else:
                stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
                backup = destination.with_name(destination.name + f".backup-{stamp}")
                if backup.exists() or backup.is_symlink():
                    raise SystemExit(f"Backup already exists: {backup}")
            os.replace(destination, backup)
        try:
            os.replace(stage, destination)
            installed = True
        except BaseException:
            if backup is not None and backup.exists() and not destination.exists():
                os.replace(backup, destination)
                backup = None
            raise
        if backup is not None:
            if no_backup:
                shutil.rmtree(backup)
                log("Replaced existing confirmed SKick installation without retained backup (--no-backup).")
            else:
                log(f"Existing installation backed up to: {backup}")
    finally:
        if stage.exists():
            shutil.rmtree(stage)


def ignore(_directory: str, names: list[str]) -> set[str]:
    ignored = {
        n
        for n in names
        if n in REPO_EXCLUDES
        or n in FILE_EXCLUDES
        or n.startswith(".skick-install-stage-")
        or n.startswith(".skick-replace-backup-")
    }
    # GitHub README artwork is repository-only and should not be duplicated into runtime installs.
    if Path(_directory).name == "assets" and "readme" in names:
        ignored.add("readme")
    return ignored


def main() -> int:
    ap = argparse.ArgumentParser(description="Safely install SKick into a filesystem Agent Skill root")
    ap.add_argument("--target", default="auto", help="Runtime id from INSTALLATION_MANIFEST.json, 'agents', or 'auto'")
    ap.add_argument("--scope", choices=["project", "user"], default="project")
    ap.add_argument("--project", type=Path, default=Path.cwd())
    ap.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--destination", type=Path, help="Explicit user-approved destination; overrides manifest path selection")
    ap.add_argument("--path-index", type=int, default=0, help="Choose an alternate declared path when a runtime has more than one")
    ap.add_argument("--force", action="store_true", help="Replace an existing destination after explicit selection; existing install is backed up by default")
    ap.add_argument("--no-backup", action="store_true", help="With --force, delete the existing destination instead of creating a sibling backup")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--list-targets", action="store_true")
    ap.add_argument("--json", action="store_true", help="emit machine-readable install state only")
    args = ap.parse_args()

    messages: list[str] = []
    def log(message: str) -> None:
        messages.append(message)
        if not args.json:
            print(message)

    source = args.source.resolve()
    project = args.project.resolve()
    manifest = load_manifest(source)
    _assert_no_source_symlinks(source)
    targets = filesystem_targets(manifest)

    if args.list_targets:
        if args.json:
            print(json.dumps(targets, indent=2))
        else:
            for pid, item in sorted(targets.items()):
                print(f"{pid:20} {item.get('status','')} project={item.get('project_paths',[])} user={item.get('user_paths',[])}")
        return 0

    target = args.target
    if target == "auto":
        matches = [m for m in detect_candidates(project) if m in targets]
        if not matches:
            raise SystemExit("Could not safely infer an active filesystem runtime. Pass --target explicitly, or use --target agents only when the host supports .agents/skills.")
        if len(matches) != 1:
            raise SystemExit("Runtime detection is ambiguous: " + ", ".join(matches) + ". Pass --target explicitly.")
        target = matches[0]
    if target not in targets:
        raise SystemExit(f"Target {target!r} has no declared filesystem Skill path. Use the managed UI adapter or generic fallback instead.")

    item = targets[target]
    status = item.get("status", "")
    declared = item.get("project_paths" if args.scope == "project" else "user_paths", [])
    if args.destination:
        raw_destination = args.destination.expanduser()
        _refuse_symlink_destination(raw_destination)
        destination = raw_destination.resolve()
    else:
        if not declared:
            raise SystemExit(f"Target {target!r} has no declared {args.scope} path in this release.")
        if args.path_index < 0 or args.path_index >= len(declared):
            raise SystemExit(f"--path-index out of range; available {args.scope} paths: {declared}")
        raw_destination = Path(os.path.expandvars(os.path.expanduser(declared[args.path_index])))
        if args.scope == "project" and not raw_destination.is_absolute():
            raw_destination = project / raw_destination
        _refuse_symlink_destination(raw_destination)
        destination = expand_path(declared[args.path_index], project, args.scope)
        _assert_manifest_destination_contained(destination, project, args.scope)

    # Protect source trees, their ancestors, and real project data regardless of --force.
    _refuse_unsafe_destination(source, project, destination, scope=args.scope)

    log(f"SKick source: {source}")
    log(f"Target runtime: {target}")
    log(f"Support status: {status}")
    log(f"Install scope: {args.scope}")
    log(f"Destination: {destination}")
    if status.startswith("ECOSYSTEM_"):
        log("WARNING: this path is ecosystem-verified; re-check the installed runtime's first-party documentation before automating global deployment.")
    if target == "agents":
        log("WARNING: .agents/skills is a shared convention. The active host must actually scan it.")

    if args.dry_run:
        log("Dry run only; no files changed.")
        if args.json:
            print(json.dumps({"target": target, "scope": args.scope, "destination": str(destination), "copy_state": "not_performed", "install_state": "planned", "discovered": "unknown", "invokable": "unknown", "live_tested": "unknown", "messages": messages}, indent=2))
        return 0

    if destination.exists() or destination.is_symlink():
        if not args.force:
            version_file = destination / "VERSION"
            version = version_file.read_text(encoding="utf-8").strip() if version_file.is_file() else "unknown"
            raise SystemExit(f"Destination already exists (version {version}): {destination}. Inspect local changes first, then rerun with --force only if replacement is intended.")
        _assert_existing_skick(destination)

    _publish_install(source, destination, force=args.force, no_backup=args.no_backup, log=log)
    log(f"Installed SKick files at: {destination}")
    log("Runtime discovery is NOT proven by the copy. Reload/refresh the host as documented and verify that a Skill named 'skick' is actually discovered and activated.")
    if args.json:
        print(json.dumps({"target": target, "scope": args.scope, "destination": str(destination), "copy_state": "copied", "install_state": "installed", "discovered": "unknown", "invokable": "unknown", "live_tested": "unknown", "messages": messages}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Synchronize adapter install-contract blocks from INSTALLATION_MANIFEST.json."""
from __future__ import annotations

import argparse
import json
import os
import re
import stat
import sys
import tempfile
from pathlib import Path, PurePosixPath

BEGIN = "<!-- SKICK-AI-INSTALL-BEGIN -->"
END = "<!-- SKICK-AI-INSTALL-END -->"
BLOCK_RE = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.S)


def fmt_paths(values: list[str] | None, none_text: str) -> str:
    if not values:
        return none_text
    return ", ".join(f"`{v}`" for v in values)


def build_block(platform_id: str, entry: dict) -> str:
    surfaces = ", ".join(entry.get("surfaces") or ["unspecified"])
    distribution = entry.get("distribution") or "No dedicated generated archive; follow the native/manual adapter path."
    verification = entry.get("verification") or ["Confirm SKick is discovered by the actual target runtime."]
    verify_lines = "\n".join(f"{i}. {line}" for i, line in enumerate(verification, 1))
    source = entry.get("source", "")
    availability = entry.get("availability") or "Availability, plan, region, and admin policy can vary; re-check current first-party documentation for this surface."
    limitations = entry.get("limitations") or []
    limitation_lines = "\n".join(f"- {x}" for x in limitations) if limitations else "- No additional platform-specific limitation is asserted beyond the normal runtime and security warnings."
    github_commands = entry.get("github_commands") or []
    github_lines = "\n".join(f"- {line}" for line in github_commands) if github_commands else "- No runtime-specific remote command is asserted. Fetch/inspect the GitHub source, then use the verified path/UI for this adapter."
    return f"""{BEGIN}
## Direct ZIP / AI installer contract

When an AI receives the SKick ZIP and the user says **\"install this\"**, use this adapter only after identifying the actual runtime/surface from environment evidence or the user's explicit target.

- **Manifest platform ID:** `{platform_id}`
- **Support status:** `{entry.get('status', 'UNSPECIFIED')}`
- **Verification status:** `{entry.get('verification_status', entry.get('status', 'UNKNOWN'))}`
- **Runtime tier:** `{entry.get('runtime_tier', 'unknown')}`
- **Native Skill support:** `{entry.get('native_skill_support', 'unknown')}`
- **Literal `@SKick`:** `{entry.get('activation', {}).get('literal_at_skick', 'unknown')}`
- **Native activation equivalent:** {entry.get('activation', {}).get('native_equivalent', 'Unknown; use the current host documentation.')}
- **Surfaces covered:** {surfaces}
- **Availability / gating:** {availability}
- **Preferred install:** {entry.get('preferred_install', 'Follow current first-party runtime documentation.')}
- **Project/local destinations:** {fmt_paths(entry.get('project_paths'), 'No filesystem project path is asserted for this surface.')}
- **User/personal destinations:** {fmt_paths(entry.get('user_paths'), 'No filesystem personal path is asserted for this surface.')}
- **Prebuilt distribution when applicable:** `{distribution}`

### GitHub source fast path

{github_lines}

Always read `../../docs/GITHUB_BOOTSTRAP.md` before treating a repository URL as installable. Native remote-install commands are allowed only when the current runtime documents them.

### Safe setup sequence

1. Read `../../START_HERE.md`, `../../INSTALLATION_MANIFEST.json`, and `../../docs/WARNINGS.md` first.
2. Inspect the target runtime and existing SKick installation before writing or uploading anything.
3. Prefer project scope when the user did not request a global/personal install and the runtime supports project Skills.
4. Preserve the complete SKick directory for directory-form Agent Skills; do not copy only `SKILL.md` when it references supporting files.
5. Do not silently install semantic repository providers, MCP servers, plugins, extensions, browser tooling, cloud CLIs, credentials, or other optional dependencies. Optional capability setup requires a separate justified and authorized path.
6. Reload/refresh/restart only as required by this runtime's documented behavior.
7. Verify discovery in the actual active surface, not only by checking that files exist.
8. Report the selected runtime, scope/path or UI flow, SKick version, verification performed, and any step that required user/admin/UI/authentication action.

### Verification

{verify_lines}

### Availability and limitations

{limitation_lines}

### Update and removal

- For filesystem installs, inspect `VERSION` and local modifications before replacement. Replace the complete Skill directory rather than mixing files from releases.
- For managed web/app/plugin installs, use the product's current update/remove controls.
- For forks, change canonical source first and rebuild generated distributions; never maintain an extracted wrapper as the source of truth.

### Runtime-specific warnings

- Do not infer paths, commands, manifest schemas, or UI controls from another platform.
- Treat downloaded Skills/plugins and bundled scripts as untrusted until reviewed.
- Never put credentials, tokens, cookies, private keys, or secrets into SKick files.
- Structural ZIP validation is not proof of successful execution in an external runtime.
- Re-check current first-party documentation before automating version-sensitive install commands.

### Primary support reference

{source}

{END}"""


def _contained_adapter(root: Path, adapter: str) -> Path:
    """Accept only regular, non-symlink adapters/<runtime>/README.md files."""
    if not isinstance(adapter, str) or not adapter or "\\" in adapter or "\x00" in adapter:
        raise ValueError("adapter path must be a nonempty POSIX relative path")
    value = PurePosixPath(adapter)
    parts = value.parts
    if (value.is_absolute() or len(parts) != 3 or parts[0] != "adapters"
            or parts[2] != "README.md" or parts[1] in {".", ".."}
            or any(component in {".", ".."} for component in adapter.split("/"))
            or ":" in adapter):
        raise ValueError("adapter path must be adapters/<runtime>/README.md without traversal")
    root = root.resolve(strict=True)
    candidate = root
    for component in parts:
        candidate = candidate / component
        if candidate.is_symlink():
            raise ValueError(f"adapter symlink is not allowed: {adapter}")
    try:
        actual = candidate.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise ValueError(f"adapter path not accessible: {adapter}") from exc
    if not actual.is_relative_to(root) or not candidate.is_file():
        raise ValueError(f"adapter outside root or not a regular file: {adapter}")
    return candidate


def _atomic_write(path: Path, content: str) -> None:
    """Replace one previously validated regular adapter file with no partial writes."""
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temp_path = Path(temp_name)
    try:
        original_mode = stat.S_IMODE(path.stat().st_mode)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
            stream.flush()
            os.fsync(stream.fileno())
        os.chmod(temp_path, original_mode)
        # The destination must not have become a symlink after the preflight.
        if path.is_symlink():
            raise ValueError(f"adapter became symlink during sync: {path}")
        os.replace(temp_path, path)
    finally:
        if temp_path.exists():
            temp_path.unlink()


def main() -> int:
    ap = argparse.ArgumentParser(description="Synchronize or check generated adapter install blocks")
    ap.add_argument("root", nargs="?", type=Path, default=Path("."))
    ap.add_argument("--check", action="store_true", help="report drift without modifying any files")
    args = ap.parse_args()
    root = args.root.resolve()
    manifest_path = root / "INSTALLATION_MANIFEST.json"
    if manifest_path.is_symlink():
        print("refusing symlink installation manifest", file=sys.stderr)
        return 1
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    platforms = manifest.get("platforms", {})
    if not isinstance(platforms, dict):
        print("manifest platforms must be a mapping", file=sys.stderr)
        return 1

    errors: list[str] = []
    adapters: dict[str, Path] = {}
    counts: dict[str, int] = {}
    # Preflight ALL supplied paths before planning any writes.
    for platform_id, entry in platforms.items():
        if not isinstance(entry, dict):
            errors.append(f"{platform_id}: invalid platform record")
            continue
        adapter = entry.get("adapter")
        try:
            path = _contained_adapter(root, adapter)
        except (ValueError, OSError) as exc:
            errors.append(f"{platform_id}: {exc}")
            continue
        adapters[platform_id] = path
        counts[adapter] = counts.get(adapter, 0) + 1
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    pending: list[tuple[Path, str]] = []
    for platform_id, entry in platforms.items():
        path = adapters[platform_id]
        if counts[entry["adapter"]] > 1:
            # Shared/provider adapters must not be overwritten with one platform's block.
            continue
        original = path.read_text(encoding="utf-8")
        block = build_block(platform_id, entry)
        if BLOCK_RE.search(original):
            updated = BLOCK_RE.sub(block, original, count=1)
        else:
            updated = original.rstrip() + "\n\n" + block + "\n"
        if updated != original:
            pending.append((path, updated))

    if args.check:
        for path, _ in pending:
            print(f"generated adapter block is stale: {path.relative_to(root)}", file=sys.stderr)
        if pending:
            return 1
        print(f"Adapter install blocks in sync ({sum(count == 1 for count in counts.values())} unique adapters)")
        return 0

    # Each changed adapter is staged atomically; the complete path set was preflighted.
    for path, updated in pending:
        try:
            _contained_adapter(root, path.relative_to(root).as_posix())
            _atomic_write(path, updated)
        except (ValueError, OSError) as exc:
            print(f"adapter write failed: {path}: {exc}", file=sys.stderr)
            return 1
    print(f"Synchronized {len(pending)} changed adapter install blocks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Detect likely AI coding-agent runtimes without pretending certainty.

Outputs candidates from project markers and installed executables.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from runtime.capabilities import discover_capabilities, load_declared_capabilities


MARKERS = {
    "antigravity": [".agents", ".gemini"],
    "claude-code": [".claude"],
    "cursor": [".cursor"],
    "codex": [".codex"],
    "pi": [".pi"],
    "deepseek": [".dsh"],
    "openhands": [".openhands"],
    "opencode": [".opencode"],
    "qoder": [".qoder"],
    "windsurf": [".windsurf"],
    "trae": [".trae"],
    "cline": [".cline"],
    "roo-code": [".roo"],
    "continue": [".continue"],
    "goose": [".goose"],
    "gemini-cli": [".gemini"],
}

EXECUTABLES = {
    "antigravity": ["antigravity", "agy"],
    "codex": ["codex"],
    "claude-code": ["claude"],
    "cursor": ["cursor"],
    "pi": ["pi"],
    "deepseek": ["dsh"],
    "gemini-cli": ["gemini"],
    "opencode": ["opencode"],
    "cline": ["cline"],
    "roo-code": ["roo"],
    "goose": ["goose"],
    "windsurf": ["windsurf"],
    "trae": ["trae"],
}


def detect(project: Path) -> dict[str, list[str]]:
    evidence: dict[str, list[str]] = {}
    for runtime, markers in MARKERS.items():
        for marker in markers:
            if (project / marker).exists():
                evidence.setdefault(runtime, []).append(f"project marker {marker}")
    for runtime, commands in EXECUTABLES.items():
        for command in commands:
            path = shutil.which(command)
            if path:
                evidence.setdefault(runtime, []).append(f"executable {command} -> {path}")
                break
    return evidence


def main() -> int:
    ap = argparse.ArgumentParser(description="Detect likely SKick host runtimes from local evidence")
    ap.add_argument("--project", type=Path, default=Path.cwd())
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--capabilities", action="store_true", help="include a conservative structured capability snapshot")
    ap.add_argument("--capabilities-file", type=Path, help="trusted host capability declaration JSON")
    ap.add_argument("--probe-network", action="store_true", help="opt in to a small active network probe")
    args = ap.parse_args()
    project = args.project.resolve()
    evidence = detect(project)
    payload = {"project": str(project), "candidates": evidence}
    if args.capabilities:
        declared = load_declared_capabilities(args.capabilities_file) if args.capabilities_file else None
        payload["capability_snapshot"] = discover_capabilities(
            project,
            declared=declared,
            active_network_probe=args.probe_network,
            runtime_candidates=evidence,
        ).to_dict()
    if args.json:
        print(json.dumps(payload, indent=2))
    elif args.capabilities:
        print(json.dumps(payload["capability_snapshot"], indent=2))
    elif not evidence:
        print("No runtime could be inferred safely from local markers. Generic environment assumed.")
    else:
        for runtime, reasons in sorted(evidence.items()):
            print(f"{runtime}: " + "; ".join(reasons))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

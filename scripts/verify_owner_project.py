#!/usr/bin/env python3
"""Read-only convention check for the owner's *new* Python+web tool layout.

This is NOT a security certification, browser test, MCP protocol test, or
an automatic rewrite of an existing repository.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

IGNORED = {'.git', '.venv', 'venv', 'node_modules', '__pycache__', '.pytest_cache'}
ROOT_PY_EXCEPTIONS = {'app.py', 'conftest.py', 'setup.py'}


def inspect(root: Path) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    for item in ('frontend', 'backend'):
        if not (root / item).is_dir():
            errors.append(f'missing {item}/ directory')
    for item in ('app.py', 'requirements.txt'):
        if not (root / item).is_file():
            errors.append(f'missing {item} at project root')

    paths: list[Path] = []
    for path in sorted(root.rglob('*')):
        rel = path.relative_to(root)
        if any(segment in IGNORED for segment in rel.parts):
            continue
        if path.is_symlink():
            errors.append(f'symlink not inspected: {rel.as_posix()}')
            continue
        if path.is_file():
            paths.append(path)
            if len(rel.parts) == 1 and path.suffix == '.py' and path.name not in ROOT_PY_EXCEPTIONS:
                errors.append(f'{rel.as_posix()}: root Python application logic belongs in backend/')
            if len(rel.parts) > 1 and rel.parts[0] == 'frontend' and path.suffix == '.py':
                errors.append(f'{rel.as_posix()}: backend Python implementation in frontend/')
            if len(rel.parts) > 1 and rel.parts[0] == 'backend' and path.suffix in {'.html', '.css', '.svg', '.js'}:
                errors.append(f'{rel.as_posix()}: frontend source belongs in frontend/')

    def safe_read(path: Path) -> str:
        if path.is_symlink() or not path.is_file():
            return ''
        try:
            return path.read_text(encoding='utf-8')[:250000]
        except (UnicodeError, OSError):
            return ''

    app = safe_read(root / 'app.py')
    if re.search(r'(?m)^\s*(?:def\s+\w+\s*\(|@\w+\.(?:route|post|get)|class\s+\w+)', app):
        errors.append('app.py must be a thin launcher; move application logic to backend/')

    config = root / 'backend' / 'config.py'
    config_text = safe_read(config)
    if not re.search(r'(?m)^\s*APP_NAME\s*=', config_text):
        errors.append('backend/config.py requires one canonical APP_NAME definition')

    definitions: list[str] = []
    for path in paths:
        rel = path.relative_to(root).as_posix()
        if not (rel == 'app.py' or rel.startswith(('frontend/', 'backend/'))):
            continue
        if path.suffix not in {'.py', '.js', '.ts'}:
            continue
        for _ in re.finditer(r'(?m)^\s*(?:(?:const|let|var)\s+)?APP_NAME\s*=', safe_read(path)):
            definitions.append(rel)
    if len(definitions) != 1 or definitions[0] != 'backend/config.py':
        errors.append(f'APP_NAME needs exactly one canonical definition in backend/config.py; found: {definitions}')

    frontend_files = [p for p in paths if p.relative_to(root).parts[:1] == ('frontend',)]
    if not any(p.suffix.lower() == '.html' for p in frontend_files):
        errors.append('frontend/ must contain HTML view(s)')
    if not any(p.suffix.lower() == '.js' for p in frontend_files):
        errors.append('frontend/ must contain vanilla JavaScript module(s)')
    if not any(p.suffix.lower() == '.css' for p in frontend_files):
        errors.append('frontend/ must contain CSS')
    combined = '\n'.join(safe_read(p) for p in frontend_files if p.suffix.lower() in {'.html', '.js', '.css'})
    if 'data-app-name' not in combined:
        errors.append('frontend branding must bind to a single public app name (data-app-name)')
    if 'textContent' not in combined:
        warnings.append('dynamic branding should use DOM textContent (do not inject unchecked HTML)')
    if '/api/public-config' not in combined:
        warnings.append('verify that public APP_NAME config flows from the canonical backend value')
    if 'prefers-reduced-motion' not in combined:
        warnings.append('reduced-motion behavior not detected; real browser test required')
    if 'bootstrap' not in combined.lower():
        errors.append('Bootstrap dependency/theming missing from frontend; reference an approved pinned version')
    svg_assets = [p for p in frontend_files if p.suffix.lower() == '.svg']
    if not svg_assets:
        errors.append('frontend/ requires an original SVG logo or icon asset')
    elif not any('<svg' in safe_read(p) for p in svg_assets):
        errors.append('frontend/ SVG asset must contain SVG markup')

    mcp = root / 'backend' / 'mcp_server.py'
    status = safe_read(root / 'MCP_STATUS.md')
    if not mcp.is_file() and not any(flag in status for flag in ('MCP_BLOCKED:', 'MCP_NOT_APPLICABLE:')):
        errors.append('MCP contract missing: backend/mcp_server.py or reasoned MCP_STATUS.md exception required')
    if mcp.is_file():
        warnings.append('MCP adapter presence does NOT prove protocol handshake, auth, or tool-call success')
    elif status:
        warnings.append('MCP exception is a declaration, not an external host capability proof')
    warnings.append('static checks cannot prove UI aesthetics, safety, MCP interoperability, or rename propagation')
    return {
        'profile': 'owner-python-web',
        'verified_scope': 'read-only static convention check',
        'root': str(root),
        'errors': errors,
        'warnings': warnings,
        'status': 'PASS_STATIC' if not errors else 'FAIL_STATIC',
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error('project root directory does not exist')
    result = inspect(args.root.resolve())
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for k in ('errors', 'warnings'):
            for message in result[k]:
                print(f'{k[:-1].upper()}: {message}')
        print(result['status'])
    return 0 if not result['errors'] else 1


if __name__ == '__main__':
    raise SystemExit(main())

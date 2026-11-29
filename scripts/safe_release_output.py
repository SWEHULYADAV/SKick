"""Narrow safety guard for generated release ZIP outputs.

This protects canonical source/input files from misdirected builder arguments.
It does not authorize publishing artifacts or modifying external installations.
"""
from __future__ import annotations

import os
from pathlib import Path
import tempfile
from typing import Callable


def validate_new_output(source_root: Path, output: Path, *, protected_inputs=(), protected_trees=()) -> Path:
    source_root = source_root.resolve(strict=True)
    requested = output.absolute()
    for part in (requested, *requested.parents):
        if part.is_symlink():
            raise ValueError(f"refusing symlink output path: {part}")
    output = requested.resolve(strict=False)
    if output == source_root or source_root in output.parents or output in source_root.parents:
        raise ValueError("release output cannot be inside or contain canonical source")
    for p in protected_inputs:
        if output == Path(p).resolve(strict=True):
            raise ValueError(f"release output would overwrite a source artifact: {p}")
    for tree in protected_trees:
        resolved = Path(tree).resolve(strict=True)
        if output == resolved or resolved in output.parents or output in resolved.parents:
            raise ValueError(f"release output overlaps protected input directory: {tree}")
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"release output already exists; choose a new filename: {output}")
    return output


def write_fresh_zip(output: Path, writer: Callable[[Path], None]) -> None:
    """Write an archive off-path then atomically publish a new, nonexisting file."""
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{output.name}.", suffix=".tmp", dir=output.parent)
    os.close(fd)
    temporary = Path(temp_name)
    try:
        writer(temporary)
        if output.exists() or output.is_symlink():
            raise FileExistsError(f"output appeared while building; refusing overwrite: {output}")
        # Atomic exclusive link creation prevents overwriting a concurrent target.
        os.link(temporary, output)
    finally:
        if temporary.exists():
            temporary.unlink()

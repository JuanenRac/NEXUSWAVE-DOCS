#!/usr/bin/env python3
"""NEXUSWAVE - copies the firmware base into the repositories that carry a locked copy.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

    python tools/sync_firmware_base.py --check    say which copies differ from NEXUSWAVE-FIRMWARE (exit 1 if any)
    python tools/sync_firmware_base.py --apply    write the headers (LF endings) and the lock of each copy

The source is NEXUSWAVE-FIRMWARE/firmware_base (its manifest.json lists the files). A copy is every
sibling NEXUSWAVE-* repository with a firmware_base.lock; its headers live in core/base.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1]
SOURCE_NAME = "NEXUSWAVE-FIRMWARE"
LOCK = "firmware_base.lock"
DEST_DIR = "core/base"


def lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def load_source(base: Path) -> tuple[str, dict[str, bytes]]:
    root = base / SOURCE_NAME / "firmware_base"
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    files = {Path(name).name: lf((root / name).read_bytes()) for name in manifest["files"]}
    return manifest["version"], files


def copies(base: Path) -> list[Path]:
    return sorted(p for p in base.glob("NEXUSWAVE-*") if p.name != SOURCE_NAME and (p / LOCK).is_file())


def lock_text(version: str, files: dict[str, bytes], order: list[str]) -> str:
    names = [n for n in order if n in files] + sorted(n for n in files if n not in order)
    digests = {f"{DEST_DIR}/{n}": hashlib.sha256(files[n]).hexdigest() for n in names}
    return json.dumps({"source": SOURCE_NAME, "version": version, "files": digests}, indent=2) + "\n"


def lock_order(path: Path) -> list[str]:
    try:
        lock = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    return [Path(name).name for name in lock.get("files", {})]


def differences(repo: Path, version: str, files: dict[str, bytes]) -> list[str]:
    out = []
    for name, data in files.items():
        target = repo / DEST_DIR / name
        if not target.is_file() or target.read_bytes() != data:
            out.append(f"{DEST_DIR}/{name}")
    lock = repo / LOCK
    wanted = lock_text(version, files, lock_order(lock))
    if not lock.is_file() or lock.read_bytes() != wanted.encode("utf-8"):
        out.append(LOCK)
    return out


def apply(repo: Path, version: str, files: dict[str, bytes]) -> None:
    (repo / DEST_DIR).mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (repo / DEST_DIR / name).write_bytes(data)
    lock = repo / LOCK
    lock.write_bytes(lock_text(version, files, lock_order(lock)).encode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--apply", action="store_true")
    parser.add_argument("--base", type=Path, default=DOCS.parent, help="folder that holds the NEXUSWAVE-* repositories")
    parser.add_argument("repos", nargs="*", help="only these copies (names)")
    args = parser.parse_args(argv)
    version, files = load_source(args.base)
    chosen = [r for r in copies(args.base) if not args.repos or r.name in args.repos]
    if args.repos and len(chosen) != len(set(args.repos)):
        print("unknown copy in the list", file=sys.stderr)
        return 2
    bad = 0
    for repo in chosen:
        diff = differences(repo, version, files)
        if not diff:
            print(f"ok       {repo.name}")
        elif args.apply:
            apply(repo, version, files)
            print(f"written  {repo.name}: {', '.join(diff)}")
        else:
            bad += 1
            print(f"differs  {repo.name}: {', '.join(diff)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

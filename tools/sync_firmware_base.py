#!/usr/bin/env python3
"""NEXUSWAVE - copies the firmware base into the repositories that carry a locked copy.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

    python tools/sync_firmware_base.py --check    say which copies differ from NEXUSWAVE-FIRMWARE (exit 1 if any)
    python tools/sync_firmware_base.py --apply    write the files (LF endings) and the lock of each copy

The source is NEXUSWAVE-FIRMWARE: firmware_base (its manifest.json lists the files) and tests. A copy is every
sibling NEXUSWAVE-* repository with a firmware_base.lock. The lock says which files the copy carries and where:
portable headers in core/base, the ESP32 files in the folder of the platform component of that repository
(firmware/components/nexuswave_platform or components/nexuswave_platform) and the shared tests in tests.
A copy that carries the platform component carries all of it, and every header that a carried file includes.
Line endings are not a difference: everything is compared with LF.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath

DOCS = Path(__file__).resolve().parents[1]
SOURCE_NAME = "NEXUSWAVE-FIRMWARE"
LOCK = "firmware_base.lock"
CORE_DIR = "core/base"
PLATFORM = "nexuswave_platform"
INCLUDE = re.compile(rb'^[ \t]*#[ \t]*include[ \t]+"([^"]+)"', re.MULTILINE)


def lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def load_source(base: Path) -> tuple[str, dict[str, bytes], dict[str, bytes]]:
    """The version, the files of the manifest (path inside firmware_base) and the tests of the source."""
    root = base / SOURCE_NAME / "firmware_base"
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    files = {name: lf((root / name).read_bytes()) for name in manifest["files"]}
    tests = base / SOURCE_NAME / "tests"
    shared = {p.name: lf(p.read_bytes()) for p in tests.glob("*") if p.is_file()} if tests.is_dir() else {}
    return manifest["version"], files, shared


def copies(base: Path) -> list[Path]:
    return sorted(p for p in base.glob("NEXUSWAVE-*") if p.name != SOURCE_NAME and (p / LOCK).is_file())


def locked(repo: Path) -> list[str]:
    """The paths the lock of a copy names, in its order."""
    lock = json.loads((repo / LOCK).read_text(encoding="utf-8"))
    return list(lock.get("files", {}))


def wanted_files(repo: Path, files: dict[str, bytes], tests: dict[str, bytes]) -> dict[str, bytes]:
    """Destination path -> content for one copy. ValueError when the lock names something that has no source."""
    core = {PurePosixPath(n).name: d for n, d in files.items() if n.startswith("core/")}
    platform = {PurePosixPath(n).name: d for n, d in files.items() if n.startswith(f"esp/{PLATFORM}/")}
    wanted: dict[str, bytes] = {}
    platform_dirs: list[str] = []
    for path in locked(repo):
        pure = PurePosixPath(path)
        parent, name = pure.parent.as_posix(), pure.name
        if pure.is_absolute() or ".." in pure.parts or ":" in path or "\\" in path:
            raise ValueError(f"unsafe path in the lock: {path}")
        if parent == CORE_DIR and name in core:
            wanted[path] = core[name]
        elif pure.parent.name == PLATFORM and name in platform:
            wanted[path] = platform[name]
            if parent not in platform_dirs:
                platform_dirs.append(parent)
        elif parent == "tests" and name in tests:
            wanted[path] = tests[name]
        else:
            raise ValueError(f"the source has no file for {path}")
    if len(platform_dirs) > 1:
        raise ValueError(f"the lock names two platform folders: {', '.join(platform_dirs)}")
    for folder in platform_dirs:
        for name, data in platform.items():
            wanted.setdefault(f"{folder}/{name}", data)
    pending = list(wanted.values())
    while pending:
        for include in INCLUDE.findall(pending.pop()):
            name = PurePosixPath(include.decode("utf-8", "replace")).name
            path = f"{CORE_DIR}/{name}"
            if name in core and path not in wanted:
                wanted[path] = core[name]
                pending.append(core[name])
    return wanted


def lock_text(version: str, wanted: dict[str, bytes]) -> str:
    digests = {path: hashlib.sha256(data).hexdigest() for path, data in wanted.items()}
    return json.dumps({"source": SOURCE_NAME, "version": version, "files": digests}, indent=2) + "\n"


def differences(repo: Path, version: str, wanted: dict[str, bytes]) -> list[str]:
    out = []
    for path, data in wanted.items():
        target = repo / path
        if not target.is_file() or lf(target.read_bytes()) != data:
            out.append(path)
    if lf((repo / LOCK).read_bytes()) != lock_text(version, wanted).encode("utf-8"):
        out.append(LOCK)
    return out


def apply(repo: Path, version: str, wanted: dict[str, bytes], changed: list[str]) -> None:
    for path in changed:
        if path == LOCK:
            continue
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_bytes(wanted[path])
    (repo / LOCK).write_bytes(lock_text(version, wanted).encode("utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--apply", action="store_true")
    parser.add_argument("--base", type=Path, default=DOCS.parent, help="folder that holds the NEXUSWAVE-* repositories")
    parser.add_argument("repos", nargs="*", help="only these copies (names)")
    args = parser.parse_args(argv)
    version, files, tests = load_source(args.base)
    chosen = [r for r in copies(args.base) if not args.repos or r.name in args.repos]
    if args.repos and len(chosen) != len(set(args.repos)):
        print("unknown copy in the list", file=sys.stderr)
        return 2
    bad = 0
    for repo in chosen:
        try:
            wanted = wanted_files(repo, files, tests)
        except ValueError as error:
            bad += 1
            print(f"error    {repo.name}: {error}")
            continue
        diff = differences(repo, version, wanted)
        if not diff:
            print(f"ok       {repo.name}")
        elif args.apply:
            apply(repo, version, wanted, diff)
            print(f"written  {repo.name}: {', '.join(diff)}")
        else:
            bad += 1
            print(f"differs  {repo.name}: {', '.join(diff)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

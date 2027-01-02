#!/usr/bin/env python3
"""Reassemble and safely unpack the committed NEH-8D source archive."""
from __future__ import annotations

import hashlib
import io
import tarfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
PARTS = ROOT / "benchmarks" / "neh8d" / "release"
OUTPUT = ROOT / "benchmarks" / "neh8d" / "package"
EXPECTED_BYTES = 36_356
EXPECTED_SHA256 = "aa0a2ee4b4948df387a46320784c4bf5158fb93b46199eb972e85621cf4008bd"


def main() -> int:
    part_paths = sorted(PARTS.glob("source_bundle.tar.xz.part[0-9][0-9]"))
    if len(part_paths) != 8:
        raise SystemExit(f"Expected 8 archive parts, found {len(part_paths)}")

    payload = b"".join(path.read_bytes() for path in part_paths)
    if len(payload) != EXPECTED_BYTES:
        raise SystemExit(f"Archive size mismatch: {len(payload)} != {EXPECTED_BYTES}")

    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"Archive SHA-256 mismatch: {digest}")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(payload), mode="r:xz") as archive:
        members = archive.getmembers()
        for member in members:
            rel = PurePosixPath(member.name)
            if rel.is_absolute() or ".." in rel.parts:
                raise SystemExit(f"Unsafe archive path: {member.name}")
            if not (member.isdir() or member.isfile()):
                raise SystemExit(f"Unsupported archive entry: {member.name}")
        archive.extractall(OUTPUT, members=members)

    print(f"Verified and extracted NEH-8D source to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

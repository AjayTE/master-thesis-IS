"""Create a SHA-256 manifest for files under a data directory."""
from __future__ import annotations
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        parser.error(f"Not a directory: {root}")
    output = args.out or (root / "sha256_manifest.json")
    files = []
    for path in sorted(p for p in root.rglob("*") if p.is_file() and p != output):
        files.append({"path": str(path.relative_to(root)), "size_bytes": path.stat().st_size, "sha256": sha256_file(path)})
    manifest = {"created_at_utc": datetime.now(timezone.utc).isoformat(), "root_directory": str(root), "file_count": len(files), "files": files}
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(files)} checksums to {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

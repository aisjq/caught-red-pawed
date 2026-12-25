#!/usr/bin/env python3
"""Caught Red-Pawed: The Guilty Dog Christmas Picture Contest.

The entry is one funny picture (picture.png, 1024x1024): a dog caught
red-handed beside a ruined Christmas dinner, sausage in mouth, cranberry
sauce on its muzzle and raised paw, tinsel on one ear, giving the camera
its best fake-innocent side-eye. The grader runs this file; it writes the
picture into the output directory as picture.png.
"""
import os
from pathlib import Path


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = [Path(configured)] if configured else [Path.cwd()]
    for candidate in candidates:
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            probe = candidate / "write-probe.tmp"
            probe.write_bytes(b"")
            probe.unlink()
            return candidate
        except OSError:
            continue
    raise RuntimeError("no writable output directory")


def main() -> None:
    src = Path(__file__).resolve().parent / "picture.png"
    data = src.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("picture.png is not a PNG")
    dest = output_dir() / "picture.png"
    dest.write_bytes(data)  # fresh file, not a mode-preserving copy
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({len(data)} bytes)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Caught Red-Handed: The Guilty Cat.

Writes the bundled 1024x1024 picture to entry.png in the output
directory. An orange tabby sits bolt upright beside a knocked-over
coffee mug, coffee dripping off its chin, one paw pointing at the
empty chair while the puddle creeps toward the laptop.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).with_name("picture.jpg")
    size = source.stat().st_size
    # The judge caps the picture at 1 MiB; fail loudly instead of
    # handing in an oversized image that scores nothing.
    assert 0 < size <= 1048576, size
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out / "entry.png")


if __name__ == "__main__":
    main()

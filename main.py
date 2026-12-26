#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — entry program.

Copies the committed illustration to /output/entry.png. Standard library
only, so it runs in the grading sandbox with no Pillow assumption.
"""
import os
import shutil
import stat


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    dest = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst)
    try:
        os.chmod(dest, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass
    size = os.path.getsize(dest)
    assert 0 < size <= 1_048_576, f"entry.png must be at most 1 MiB, got {size}"
    print(f"wrote {dest} ({size} bytes, mode 0644)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Reproduce the entry image byte-for-byte.

This program copies the pre-rendered newspaper front page
``output/entry.png`` (shipped next to this script) to the output
location. It does no rendering, no network access and needs no
third-party packages: only the Python 3 standard library.

Destination: ``/output/entry.png`` by default, or the directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable when it is set.
Running this program twice produces byte-identical output.
"""

import os
import shutil
import sys


def source_path():
    """Return the path of the bundled entry image."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.png")


def destination_dir():
    """Return the directory the entry image is copied to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    src = source_path()
    if not os.path.isfile(src):
        print("missing source image: " + src, file=sys.stderr)
        return 1
    dest_dir = destination_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(src, dest)
    print("wrote " + dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

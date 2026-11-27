#!/usr/bin/env python3
"""Entry point for the news-image-20261126 bounty (b202, numbers variant).

The graded image is rendered at build time by gen.py and committed to this
repository as entry.png. At grade time the grader runs in a stdlib-only
environment, so this file must import nothing beyond the standard library.

What it does:
  1. Locates entry.png next to this file (the repository root).
  2. Copies it to $MAKEFUN_OUTPUT_DIR/entry.png (default: ./out/entry.png).
  3. Makes the output world-readable (mode 0644) so the scorer can read it.

It never writes beside main.py, never uses temporary files, and never
changes permissions on any directory.
"""
import os
import shutil
import sys


def main():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(repo_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(dst) == os.path.abspath(src):
        print("output is the source file itself; nothing to copy")
        return 0
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

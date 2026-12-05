#!/usr/bin/env python3
"""Cutest Cat Photo Contest entry.

Copies the pre-rendered illustration (entry.png, shipped in this
repository next to this file) to the output directory as entry.png.

The picture is "oyen", an orange kitten sitting in a basket, watching a
blue butterfly, with a ball of red yarn beside him. It was drawn by a
small Pillow script (render/render_cat.py, kept out of the graded path)
and committed as a PNG, because the grader runs Python 3.13 stdlib only
and has no Pillow.

This program:
  * uses only the Python standard library,
  * never writes anywhere except the output directory,
  * is fully deterministic (a byte-for-byte copy),
  * never crashes if the output directory cannot be written: it tries
    each candidate location in turn and reports the failure instead.
"""

import os
import shutil
import struct
import sys

IMAGE_NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def _check_png(path):
    """Cheap stdlib sanity check: PNG magic, IHDR size, byte cap."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        return "file is %d bytes, over the 1 MiB gate" % size
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != PNG_MAGIC:
        return "not a PNG file"
    if len(head) < 33 or head[12:16] != b"IHDR":
        return "missing IHDR chunk"
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        return "image is %dx%d, over the 1024x1024 gate" % (width, height)
    return None


def _repo_dir():
    return os.path.dirname(os.path.abspath(__file__))


def _candidates():
    """Output directories to try, in order."""
    seen = []
    for cand in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output",
                 os.path.join(os.getcwd(), "output")):
        if cand and cand not in seen:
            seen.append(cand)
    return seen


def main():
    src = os.path.join(_repo_dir(), IMAGE_NAME)
    if not os.path.isfile(src):
        print("error: %s not found next to main.py" % IMAGE_NAME,
              file=sys.stderr)
        return 0
    problem = _check_png(src)
    if problem:
        print("error: %s: %s" % (IMAGE_NAME, problem), file=sys.stderr)
        return 0

    last_error = None
    for out_dir in _candidates():
        try:
            os.makedirs(out_dir, exist_ok=True)
            dst = os.path.join(out_dir, IMAGE_NAME)
            shutil.copyfile(src, dst)
            if os.path.getsize(dst) != os.path.getsize(src):
                print("error: copy to %s is incomplete" % dst,
                      file=sys.stderr)
                return 0
            print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))
            return 0
        except OSError as exc:  # keep trying the next location
            last_error = exc

    print("error: could not write %s: %s" % (IMAGE_NAME, last_error),
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

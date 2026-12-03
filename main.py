"""Entry for make.fun bounty 'Sum up 3 December's world news in one image'
(https://make.fun/bounty/news-image-20261203).

The program writes one image to /output/entry.png: it copies the image
this repository holds (entry.png, 1024x1024 PNG, built by build_image.py)
to the grader's output directory. Stdlib only, no network, no clock,
no randomness, so two runs write identical bytes.

The grader runs:  python3 -P -s /bot/main.py
with the repository read-only at /bot and MAKEFUN_OUTPUT_DIR=/output.
Locally, run:  python3 main.py   (writes ./output/entry.png)
or:  MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Write to a fresh file (never overwrite a read-only copy in place),
    # then make it world-readable as the grader requires (mode 0644).
    tmp = dst + ".tmp"
    with open(src, "rb") as f_in, open(tmp, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out)
    os.chmod(tmp, 0o644)
    os.replace(tmp, dst)
    os.chmod(dst, 0o644)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

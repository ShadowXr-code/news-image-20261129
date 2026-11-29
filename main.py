#!/usr/bin/env python3
"""Entry program for the 29 November 2026 world-news image.

The front page (entry.png) is drawn by draw.py and held in this
repository. This program only copies that file to the output
directory, so two runs write the same bytes. Python standard
library only, no network.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # A plain copy: no drawing, no randomness, no network, so the
    # output bytes are exactly the bytes held in this repository.
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Make a grid of frames from a clip, for checking lip-sync by eye."""
import argparse
import math
import subprocess
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("clip", type=Path)
    p.add_argument("-o", "--output", type=Path)
    p.add_argument("--fps", type=float, default=3)
    p.add_argument("--columns", type=int, default=6)
    a = p.parse_args()
    if a.fps <= 0 or a.columns <= 0:
        p.error("--fps and --columns must be positive")
    if not a.clip.is_file():
        p.error(f"no such file: {a.clip}")
    out = a.output or a.clip.with_name(a.clip.stem + "_sheet.png")
    seconds = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(a.clip)], text=True))
    rows = max(1, math.ceil(seconds * a.fps / a.columns))
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(a.clip), "-vf",
         f"fps={a.fps},scale=240:-2,tile={a.columns}x{rows}:padding=4",
         "-frames:v", "1", str(out)], check=True)
    print(out)


if __name__ == "__main__":
    main()

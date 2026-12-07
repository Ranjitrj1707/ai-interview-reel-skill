#!/usr/bin/env python3
"""Export a vertical 1080x1920, 30 fps mp4 with audio at about -14 LUFS."""
import argparse
import subprocess
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    if not a.source.is_file():
        p.error(f"no such file: {a.source}")
    if a.source.resolve() == a.output.resolve():
        p.error("source and output must be different files")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(a.source),
         "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,"
                "crop=1080:1920,setsar=1,fps=30",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
         "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
         "-movflags", "+faststart", str(a.output)], check=True)
    print(a.output)


if __name__ == "__main__":
    main()

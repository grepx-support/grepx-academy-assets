"""Render a post spec to JPG (still) and optionally MP4 (animated).

Usage: python -m render.cli specs/*.json [--video]
Outputs img/<year>/<code>.jpg and video/<year>/<code>.mp4.
"""
import argparse
import json
import pathlib
import subprocess

import cairocffi as cairo
from PIL import Image

from . import brand as b
from .templates import steps, quiz, split, offer

TEMPLATES = {"steps": steps, "quiz": quiz, "split": split, "offer": offer}
FPS, DUR = 30, 7.0


def _surface():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, b.W, b.H)
    return s, cairo.Context(s)


def still(spec, tpl, out):
    s, cr = _surface()
    tpl.draw(cr, spec)
    s.flush()
    img = Image.frombuffer("RGBA", (b.W, b.H), bytes(s.get_data()), "raw", "BGRA", 0, 1)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, quality=92)


def video(spec, tpl, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0",
         "-s", f"{b.W}x{b.H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
         "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
         "-movflags", "+faststart", str(out)],
        stdin=subprocess.PIPE)
    s, cr = _surface()
    for k in range(int(FPS * DUR)):
        tpl.draw(cr, spec, k / FPS)
        s.flush()
        ff.stdin.write(bytes(s.get_data()))
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError("ffmpeg failed")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("specs", nargs="+")
    ap.add_argument("--video", action="store_true")
    a = ap.parse_args()
    for path in a.specs:
        spec = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        tpl = TEMPLATES[spec.get("template", "steps")]
        year = spec["date"][:4]
        still(spec, tpl, pathlib.Path(f"img/{year}/{spec['code']}.jpg"))
        if a.video:
            video(spec, tpl, pathlib.Path(f"video/{year}/{spec['code']}.mp4"))
        print(spec["code"], "ok")


if __name__ == "__main__":
    main()

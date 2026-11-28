"""Pad README side images with transparent space (top/bottom) so a floated
image is about as tall as the text beside it on GitHub's desktop layout.
That stops the text from wrapping under the image.

Usage: python scripts/pad_images.py
Tune the RATIO values (height / width) if the text next to an image changes.
"""
from pathlib import Path

from PIL import Image, ImageSequence

ASSETS = Path(__file__).resolve().parent.parent / "assets"

AVATAR_RATIO = 1.25         # "Hey, I'm Zahid!" section
CURRENT_FOCUS_RATIO = 1.75  # "What am I into?" section


def pad_frame(frame: Image.Image, ratio: float) -> Image.Image:
    frame = frame.convert("RGBA")
    w, h = frame.size
    new_h = max(h, round(w * ratio))
    canvas = Image.new("RGBA", (w, new_h), (0, 0, 0, 0))
    canvas.paste(frame, (0, (new_h - h) // 2))
    return canvas


def pad_png(src: str, dst: str, ratio: float) -> None:
    pad_frame(Image.open(ASSETS / src), ratio).save(ASSETS / dst, optimize=True)


def pad_gif(src: str, dst: str, ratio: float) -> None:
    gif = Image.open(ASSETS / src)
    frames, durations = [], []
    for frame in ImageSequence.Iterator(gif):
        frames.append(pad_frame(frame, ratio))
        durations.append(frame.info.get("duration", gif.info.get("duration", 100)))
    frames[0].save(
        ASSETS / dst,
        save_all=True,
        append_images=frames[1:],
        duration=durations,
        loop=gif.info.get("loop", 0),
        disposal=2,
        optimize=False,
    )


if __name__ == "__main__":
    pad_png("avatar.png", "avatar-padded.png", AVATAR_RATIO)
    pad_gif("current-focus.gif", "current-focus-padded.gif", CURRENT_FOCUS_RATIO)
    print("done")

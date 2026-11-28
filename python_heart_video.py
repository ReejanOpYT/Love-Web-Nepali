#!/usr/bin/env python3
"""
Neon heart video generator - "I love you" in 20 languages.
Inspired by the Python turtle heart video / Instagram reel.
Requires: Pillow, numpy, ffmpeg

Run:  python3 python_heart_video.py
Output: videos/surprise-heart.mp4
"""
import math
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = H = 640
FPS = 20
DURATION = 12                      # seconds
FONTPATH = "/data/user/0/ai.antigem/files/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos")
OUT = os.path.join(OUTDIR, "surprise-heart.mp4")

# Romanized so every phrase renders with DejaVu font (no missing-glyph boxes)
PHRASES = [
    "I love you", "Te amo", "Je t'aime", "Ich liebe dich", "Ti amo",
    "Aku cinta kamu", "Sen seviyorum", "Saranghae", "Wo ai ni",
    "Main tumse pyaar karta hoon", "Tumse pyaar", "Ya tebya lyublyu",
    "S'agapo", "Anh yeu em", "Kocham cie", "Ik hou van jou",
    "Jag alskar dig", "T'estimo", "Ya kahau", "Mon amour",
]


def heart(t):
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
    return x, y


def build_phrase_images():
    font = ImageFont.truetype(FONTPATH, 18)
    items = []
    n = len(PHRASES)
    for i, text in enumerate(PHRASES):
        t = 2 * math.pi * i / n
        x, y = heart(t)
        x2, y2 = heart(t + 0.02)
        angle = math.degrees(math.atan2(y2 - y, x2 - x))
        if angle > 90 or angle < -90:
            angle += 180
        px = W / 2 + x * (W / 40)
        py = H / 2 - y * (W / 40) - 20

        bbox = ImageDraw.Draw(Image.new("RGB", (1, 1))).textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        layer = Image.new("RGBA", (tw + 24, th + 24), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        d.text((12 - bbox[0], 12 - bbox[1]), text, font=font, fill=(255, 45, 85, 255))
        layer = layer.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)

        glow = layer.filter(ImageFilter.GaussianBlur(9))
        glow = Image.blend(Image.new("RGBA", glow.size, (0, 0, 0, 0)), glow, 1.0)
        items.append((glow, layer, int(px - layer.width / 2), int(py - layer.height / 2)))
    return items


def scale_alpha(img, factor):
    out = img.copy()
    out.putalpha(out.getchannel("A").point(lambda p: int(p * factor)))
    return out


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    items = build_phrase_images()
    total = FPS * DURATION
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-", "-an", "-vcodec", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "22", "-movflags", "+faststart", OUT,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for frame in range(total):
        sec = frame / FPS
        base = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        for i, (glow, crisp, px, py) in enumerate(items):
            # phrases appear one by one in the first 5 seconds
            appear = min(1.0, max(0.0, (sec - i * 0.25) / 0.6))
            if appear <= 0:
                continue
            flicker = 0.72 + 0.28 * math.sin(sec * 2.4 + i * 1.7) if sec > 5 else 1.0
            a = appear * flicker
            base.alpha_composite(scale_alpha(glow, a), (px, py))
            base.alpha_composite(scale_alpha(glow, a * 0.7), (px, py))
            base.alpha_composite(scale_alpha(crisp, a), (px, py))
        proc.stdin.write(base.convert("RGB").tobytes())
        if frame % 40 == 0:
            print(f"frame {frame}/{total}")
    proc.stdin.close()
    proc.wait()
    print("saved:", OUT)


if __name__ == "__main__":
    main()

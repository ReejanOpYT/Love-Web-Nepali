#!/usr/bin/env python3
"""
Neon heart video generator - "I love you" in many languages.
Inspired by the Python turtle heart video / Instagram reel.
Requires: Pillow, ffmpeg

Run:  python3 python_heart_video.py
Output: videos/surprise-heart.mp4
"""
import math
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = H = 720
FPS = 30
DURATION = 12
FONTPATH = "/data/user/0/ai.antigem/files/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos")
OUT = os.path.join(OUTDIR, "surprise-heart.mp4")

# Romanized phrases so every one renders with the DejaVu font (no missing-glyph boxes)
PHRASES = [
    "I love you", "Te amo", "Je t'aime", "Ich liebe dich", "Ti amo",
    "Aku cinta kamu", "Sen seviyorum", "Saranghae", "Wo ai ni",
    "Main tumse pyaar karta hoon", "Tumse pyaar", "Ya tebya lyublyu",
    "S'agapo", "Anh yeu em", "Kocham cie", "Ik hou van jou",
    "Jag alskar dig", "T'estimo", "Ya kahau", "Mon amour",
    "Te quiero", "Eu te amo", "Ti voglio bene", "Ich hab dich lieb",
    "Je t'adore", "Dil se pyar", "Tum mere ho", "Pyar hai tumse",
    "Ai shiteru", "Suki desu", "Saranghae yo", "Anh yeu em nhieu",
    "Kocham cie bardzo", "Miluji te", "Milujem ta", "Volim te",
    "Te iubesc", "Te iubesc mult", "Sag seni seviyorum", "Ngi yeu em",
    "Phom rak thoe", "Rak ter", "Main tumhe pyar karta hoon",
    "Tumi amake bhalobasho", "Unnai kadhalikiren", "Nanu preethi",
    "Tchamo", "Men seni suyemen", "Te adoro", "Amo te",
]


def heart(t):
    x = 16 * math.sin(t) ** 3
    y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
    return x, y


def build_phrase_images():
    font = ImageFont.truetype(FONTPATH, 15)
    items = []
    total = len(PHRASES)

    # Outer ring + a smaller inner ring fill the whole heart
    for i, text in enumerate(PHRASES):
        if i < 30:                       # outer heart outline
            t = 2 * math.pi * i / 30
            ring = 1.0
        else:                            # inner heart, nicely filling the middle
            t = 2 * math.pi * (i - 30) / (total - 30)
            ring = 0.55

        x, y = heart(t)
        x2, y2 = heart(t + 0.02)
        angle = math.degrees(math.atan2(y2 - y, x2 - x))
        if angle > 90 or angle < -90:
            angle += 180

        scale = (W / 40) * ring
        px = W / 2 + x * scale
        py = H / 2 - y * scale - (18 if ring == 1.0 else -6)

        bbox = ImageDraw.Draw(Image.new("RGB", (1, 1))).textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        layer = Image.new("RGBA", (tw + 18, th + 18), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        d.text((9 - bbox[0], 9 - bbox[1]), text, font=font, fill=(255, 50, 90, 255))
        layer = layer.rotate(angle, expand=True, resample=Image.Resampling.BICUBIC)

        glow = layer.filter(ImageFilter.GaussianBlur(6))
        items.append((glow, layer, int(px - layer.width / 2), int(py - layer.height / 2)))
    return items


def scale_alpha(img, factor):
    out = img.copy()
    out.putalpha(out.getchannel("A").point(lambda p: int(p * factor)))
    return out


def smoothstep(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    items = build_phrase_images()
    total = FPS * DURATION
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS),
        "-i", "-", "-an", "-vcodec", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "20", "-movflags", "+faststart", OUT,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for frame in range(total):
        sec = frame / FPS
        base = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        for i, (glow, crisp, px, py) in enumerate(items):
            appear = smoothstep((sec - i * 0.12) / 0.9)
            if appear <= 0:
                continue
            # gentle continuous neon flicker after everything has appeared
            flicker = 1.0 if sec < 6 else 0.82 + 0.18 * math.sin(sec * 2.0 + i * 1.3)
            a = appear * flicker
            base.alpha_composite(scale_alpha(glow, a), (px, py))
            base.alpha_composite(scale_alpha(glow, a * 0.65), (px, py))
            base.alpha_composite(scale_alpha(crisp, a), (px, py))
        proc.stdin.write(base.convert("RGB").tobytes())
        if frame % 60 == 0:
            print(f"frame {frame}/{total}")
    proc.stdin.close()
    proc.wait()
    print("saved:", OUT)


if __name__ == "__main__":
    main()

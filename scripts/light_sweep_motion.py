"""Generate 0-credit halo-free directional softbox light-sweep animation for darkroom stills."""

import argparse
import math
import os
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
APEX_X, APEX_Y, RADIUS = 960.0, 546.0, 2200.0
CENTER_Y = APEX_Y + RADIUS


def y_arc(x: float) -> float:
    return CENTER_Y - math.sqrt(max(0.0, RADIUS * RADIUS - (x - APEX_X) ** 2))


def find_font() -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for p in (
        r"C:\Windows\Fonts\georgia.ttf",
        "/System/Library/Fonts/Supplemental/Georgia.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ):
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, 22)
            except Exception:
                pass
    return ImageFont.load_default()


def main() -> None:
    ap = argparse.ArgumentParser(description="Render 0-credit optical softbox light-sweep clip")
    ap.add_argument("--input", required=True, help="Aligned 1920x1080 darkroom still PNG")
    ap.add_argument("--output", required=True, help="Output MP4 clip path")
    ap.add_argument("--frames", type=int, default=55, help="Exact frame count at 24fps")
    ap.add_argument("--strip", default="", help="Optional 2x2 progression preview JPG path")
    args = ap.parse_args()

    out_mp4 = Path(args.output)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)

    srgb = np.array(Image.open(args.input).convert("RGB").resize((W, H), Image.Resampling.LANCZOS), dtype=np.float32) / 255.0
    lin = np.power(np.clip(srgb, 0.0, 1.0), 2.2)

    xs = np.arange(W, dtype=np.float32)[None, :]
    ys = np.arange(H, dtype=np.float32)[:, None]
    arc_ys = np.array([y_arc(float(x)) for x in range(W)], dtype=np.float32)[None, :]
    geo_mask = (ys >= (arc_ys + 2.0)).astype(np.float32)
    soft_mask = cv2.GaussianBlur(geo_mask, (0, 0), sigmaX=2.5, sigmaY=2.5)[:, :, None]

    cmd = [
        "ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-",
        "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None

    n = max(2, args.frames)
    sample_indices = {0, n // 3, (2 * n) // 3, n - 1}
    samples = {}
    tint = np.array([1.03, 1.00, 0.94], dtype=np.float32)[None, None, :]

    for t in range(n):
        u = 0.5 - 0.5 * math.cos(math.pi * t / float(n - 1))
        ramp = 0.42 + 0.58 * min(1.0, u / 0.72)
        base_gain = (1.0 - soft_mask) + soft_mask * ramp

        bx = 360.0 + (1320.0 - 360.0) * u
        by = y_arc(bx) + 32.0
        dist2 = ((xs - bx) / 360.0) ** 2 + ((ys - by) / 160.0) ** 2
        beam = np.exp(-0.5 * dist2)[:, :, None]

        # Pure multiplicative gain so black sky remains untouched (zero halo)
        out_lin = lin * (base_gain + soft_mask * beam * 0.42 * tint)
        out_lin = np.clip(out_lin / (1.0 + 0.08 * out_lin) * 1.05, 0.0, 1.0)
        out_srgb = np.clip(np.power(out_lin, 1.0 / 2.2) * 255.0 + 0.5, 0, 255).astype(np.uint8)

        proc.stdin.write(out_srgb.tobytes())
        if t in sample_indices:
            samples[t] = out_srgb

    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed during light-sweep encoding")
    print(f"Rendered {n}-frame light sweep -> {out_mp4}")

    if args.strip:
        strip_path = Path(args.strip)
        strip_path.parent.mkdir(parents=True, exist_ok=True)
        tw, th = 960, 540
        strip = Image.new("RGB", (tw * 2, th * 2), (10, 10, 10))
        draw = ImageDraw.Draw(strip)
        font = find_font()
        for idx, fno in enumerate(sorted(samples)):
            r, c = divmod(idx, 2)
            ox, oy = c * tw, r * th
            strip.paste(Image.fromarray(samples[fno]).resize((tw, th), Image.Resampling.LANCZOS), (ox, oy))
            draw.rectangle([ox + 12, oy + 12, ox + 260, oy + 46], fill=(12, 12, 12))
            draw.text((ox + 20, oy + 16), f"Optical Sweep F{fno:02d}", fill=(244, 239, 230), font=font)
        strip.save(strip_path, quality=92)
        print(f"Saved progression strip -> {strip_path}")


if __name__ == "__main__":
    main()

"""Audit all motion clips in assets/clips_motion/ for first-frame anchoring and dome stability."""

import argparse
import json
import math
import os
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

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
                return ImageFont.truetype(p, 16)
            except Exception:
                pass
    return ImageFont.load_default()


def grab_frame_1080(mp4: Path, frame_idx: int) -> np.ndarray:
    raw = subprocess.check_output(
        [
            "ffmpeg", "-v", "error", "-i", str(mp4),
            "-vf", f"fps=24,select=eq(n\\,{frame_idx}),scale=1920:1080:flags=lanczos:force_original_aspect_ratio=increase,crop=1920:1080",
            "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
        ]
    )
    return np.frombuffer(raw[: 1920 * 1080 * 3], dtype=np.uint8).reshape((1080, 1920, 3))


def main() -> None:
    ap = argparse.ArgumentParser(description="Audit motion clips against aligned stills and red dome arc")
    ap.add_argument("--project", required=True, help="Project directory")
    ap.add_argument("--max-anchor-mae", type=float, default=35.0, help="Anchor MAE threshold")
    args = ap.parse_args()

    project = Path(args.project).resolve()
    cuts = {int(c["shot"]): c for c in json.loads((project / "reference" / "cuts.json").read_text(encoding="utf-8"))}
    aligned_dir = project / "assets" / "stills_aligned"
    clips_dir = project / "assets" / "clips_motion"
    review_dir = project / "review"
    review_dir.mkdir(parents=True, exist_ok=True)

    clip_items = []
    for p in sorted(clips_dir.glob("shot_*.mp4")):
        m = re.match(r"shot_(\d+)\.mp4$", p.name)
        if m:
            clip_items.append((int(m.group(1)), p))

    if not clip_items:
        print(f"No clips found in {clips_dir}")
        return

    tw, th = 480, 270
    strip = Image.new("RGB", (tw * 3, th * len(clip_items)), (12, 12, 12))
    draw = ImageDraw.Draw(strip)
    font = find_font()
    arc_pts = [(tx, y_arc(tx * (1920 / tw)) * (th / 1080)) for tx in range(0, tw, 4)]

    report = []
    for row_idx, (snum, mp4) in enumerate(clip_items):
        still_path = aligned_dir / f"shot_{snum:02d}.png"
        cut_frames = int(cuts[snum]["frames"])
        end_idx = max(1, cut_frames - 1)

        probe = json.loads(
            subprocess.check_output(
                ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,duration", "-of", "json", str(mp4)],
                text=True,
            )
        )["streams"][0]

        still_arr = np.array(Image.open(still_path).convert("RGB"))
        f0 = grab_frame_1080(mp4, 0)
        fend = grab_frame_1080(mp4, end_idx)

        anchor_mae = float(np.mean(np.abs(f0.astype(np.float32) - still_arr.astype(np.float32))))
        motion_mae = float(np.mean(np.abs(fend.astype(np.float32) - f0.astype(np.float32))))
        status = "WARN_FALLBACK" if anchor_mae > args.max_anchor_mae else "OK"

        rec = {
            "shot": snum,
            "width": probe.get("width"),
            "height": probe.get("height"),
            "duration": probe.get("duration"),
            "cut_frames": cut_frames,
            "anchor_mae_f0": round(anchor_mae, 2),
            "motion_mae_end": round(motion_mae, 2),
            "status": status,
        }
        report.append(rec)
        print(f"Shot #{snum:02d}: {probe.get('width')}x{probe.get('height')} dur={probe.get('duration')}s | anchorMAE={anchor_mae:.2f} | motionMAE={motion_mae:.2f} -> {status}")

        oy = row_idx * th
        for col_idx, (arr, label) in enumerate([
            (still_arr, f"#{snum:02d} Aligned Still"),
            (f0, f"#{snum:02d} Clip F0 (MAE={anchor_mae:.1f})"),
            (fend, f"#{snum:02d} End F{end_idx} (dMAE={motion_mae:.1f})"),
        ]):
            ox = col_idx * tw
            strip.paste(Image.fromarray(arr).resize((tw, th), Image.Resampling.LANCZOS), (ox, oy))
            draw.line([(ox + px, oy + py) for px, py in arc_pts], fill=(255, 45, 45), width=2)
            draw.rectangle([ox + 4, oy + 4, ox + 300, oy + 26], fill=(0, 0, 0))
            draw.text((ox + 8, oy + 6), label, fill=(255, 240, 180), font=font)

    strip_out = review_dir / "motion_qa_strip.jpg"
    strip.save(strip_out, quality=92)
    (review_dir / "motion_qa_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Saved motion QA strip -> {strip_out}")


if __name__ == "__main__":
    main()

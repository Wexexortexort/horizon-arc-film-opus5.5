"""Pixel-align all raw stills to the locked R=2200px dome apex (y=546px) and generate red-arc QC grid."""

import argparse
import json
import math
import os
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

TARGET_W, TARGET_H = 1920, 1080
APEX_X, APEX_Y, RADIUS = 960.0, 546.0, 2200.0
CENTER_Y = APEX_Y + RADIUS
OVERSCAN_SCALE = 1.07


def find_en_font(custom: str | None = None, size: int = 18) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = ([custom] if custom else []) + [
        r"C:\Windows\Fonts\georgia.ttf",
        "/System/Library/Fonts/Supplemental/Georgia.ttf",
        "/Library/Fonts/Georgia.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        r"C:\Windows\Fonts\times.ttf",
    ]
    for p in candidates:
        if p and os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def y_arc(x: float) -> float:
    return CENTER_Y - math.sqrt(max(0.0, RADIUS * RADIUS - (x - APEX_X) ** 2))


def crop_to_16x9(im: Image.Image) -> Image.Image:
    w, h = im.size
    target_ar = 16.0 / 9.0
    if abs(w / float(h) - target_ar) < 0.015:
        return im
    if w / float(h) > target_ar:
        nw = int(round(h * target_ar))
        return im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    nh = int(round(w / target_ar))
    return im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))


def find_raw_still(raw_dir: Path, shot_num: int) -> Path:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = raw_dir / f"shot_{shot_num:02d}{ext}"
        if p.exists():
            return p
    raise FileNotFoundError(f"Missing raw still for shot #{shot_num:02d} in {raw_dir}")


def detect_dome_apex(im_16x9: Image.Image, avoid_center_moon: bool = False) -> float:
    im_1080 = im_16x9.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
    arr = np.array(im_1080)
    gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY).astype(np.float32)
    gray_s = cv2.GaussianBlur(gray, (21, 9), 0)
    gy = np.abs(cv2.Sobel(gray_s, cv2.CV_32F, 0, 1, ksize=5))

    if avoid_center_moon:
        xs = list(range(540, 820, 15)) + list(range(1100, 1380, 15))
    else:
        xs = list(range(600, 1321, 15))

    ests, wts = [], []
    for x in xs:
        y_exp = y_arc(x)
        y0 = max(240, int(y_exp - 200))
        y1 = min(860, int(y_exp + 200))
        col = gy[y0:y1, x]
        if col.size == 0:
            continue
        idx = int(np.argmax(col))
        ests.append((y0 + idx) - (y_exp - APEX_Y))
        wts.append(float(col[idx]))

    if not ests:
        return APEX_Y
    pairs = sorted(zip(ests, wts), key=lambda p: p[0])
    total_w = sum(w for _, w in pairs) + 1e-6
    cum = 0.0
    for val, w in pairs:
        cum += w
        if cum >= 0.5 * total_w:
            return float(val)
    return APEX_Y


def shift_with_seamless_extend(im_16x9: Image.Image, target_dy: int) -> Image.Image:
    os_w = int(round(TARGET_W * OVERSCAN_SCALE))
    os_h = int(round(TARGET_H * OVERSCAN_SCALE))
    im_os = im_16x9.resize((os_w, os_h), Image.Resampling.LANCZOS)
    arr = np.array(im_os)
    cx = (os_w - TARGET_W) // 2
    arr = arr[:, cx : cx + TARGET_W, :]

    margin_y = (os_h - TARGET_H) // 2
    desired_cy = margin_y - target_dy
    pad_top = max(0, -desired_cy)
    pad_bot = max(0, desired_cy + TARGET_H - os_h)

    if pad_top > 0 or pad_bot > 0:
        padded = cv2.copyMakeBorder(arr, pad_top, pad_bot, 0, 0, borderType=cv2.BORDER_REFLECT_101)
        if pad_top > 0:
            top_band = padded[: pad_top + 16, :, :].astype(np.float32)
            row_med = np.median(arr[:12, :, :], axis=0, keepdims=True).astype(np.float32)
            blur_band = cv2.GaussianBlur(top_band, (51, 31), 0)
            mix = 0.65 * blur_band + 0.35 * row_med
            alpha = np.linspace(1.0, 0.0, pad_top + 16, dtype=np.float32)[:, None, None]
            padded[: pad_top + 16] = np.clip(alpha * mix + (1.0 - alpha) * top_band, 0, 255).astype(np.uint8)
        cy = desired_cy + pad_top
        out_arr = padded[cy : cy + TARGET_H, :, :]
    else:
        out_arr = arr[desired_cy : desired_cy + TARGET_H, :, :]
    return Image.fromarray(out_arr, mode="RGB")


def fit_and_shift_zoom_crop(im_16x9: Image.Image, dy: int) -> Image.Image:
    """Scale natively so vertical shift dy crops cleanly without 1px streaks or bottom mirrors."""
    if dy == 0:
        return im_16x9.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
    pad = abs(dy) * 2
    scale_w = TARGET_W + int(round(pad * (TARGET_W / float(TARGET_H))))
    scale_h = TARGET_H + pad
    scaled = im_16x9.resize((scale_w, scale_h), Image.Resampling.LANCZOS)
    x0 = (scale_w - TARGET_W) // 2
    y0 = max(0, min(scale_h - TARGET_H, pad // 2 - dy))
    return scaled.crop((x0, y0, x0 + TARGET_W, y0 + TARGET_H))


def main() -> None:
    ap = argparse.ArgumentParser(description="Align N raw stills to R=2200px dome arc")
    ap.add_argument("--project", required=True, help="Project directory")
    ap.add_argument(
        "--style",
        choices=["minimalist", "documentary"],
        default="minimalist",
        help="Aesthetic mode: minimalist (Opus 5.5 polarity) or documentary (gentle zoom-crop, real depth)",
    )
    ap.add_argument("--en-font", default=None, help="Optional serif font path for QC badges")
    args = ap.parse_args()

    project = Path(args.project).resolve()
    sb = json.loads((project / "storyboard" / "storyboard.json").read_text(encoding="utf-8"))
    raw_dir = project / "assets" / "stills_raw"
    aligned_dir = project / "assets" / "stills_aligned"
    aligned_dir.mkdir(parents=True, exist_ok=True)
    review_dir = project / "review"
    review_dir.mkdir(parents=True, exist_ok=True)

    overrides_path = review_dir / "dy_overrides.json"
    overrides = json.loads(overrides_path.read_text(encoding="utf-8")) if overrides_path.exists() else {}

    n_shots = len(sb)
    cols = 6 if n_shots >= 18 else max(2, math.ceil(math.sqrt(n_shots)))
    rows = math.ceil(n_shots / cols)
    tw, th = 480, 270
    sheet = Image.new("RGB", (cols * tw, rows * th), (14, 14, 14))
    draw = ImageDraw.Draw(sheet)
    font = find_en_font(args.en_font, 18)
    arc_pts = [(tx, y_arc(tx * (TARGET_W / tw)) * (th / TARGET_H)) for tx in range(0, tw, 4)]

    report = []
    flagged = []

    for idx, item in enumerate(sb):
        snum = int(item["shot"])
        is_final = idx == n_shots - 1
        pol = item.get("polarity", "DARK")
        im_raw = crop_to_16x9(Image.open(find_raw_still(raw_dir, snum)).convert("RGB"))

        if str(snum) in overrides:
            dy = int(overrides[str(snum)])
            det_apex = APEX_Y - dy
        elif args.style == "documentary" and (is_final or item.get("keep_unshifted", False)):
            dy = 0
            det_apex = APEX_Y
        else:
            det_apex = detect_dome_apex(im_raw, avoid_center_moon=(snum == 1))
            clamp = 44 if args.style == "documentary" else 110
            dy = max(-clamp, min(clamp, int(round(APEX_Y - det_apex))))

        im_al = (
            fit_and_shift_zoom_crop(im_raw, dy)
            if args.style == "documentary"
            else shift_with_seamless_extend(im_raw, dy)
        )
        out_path = aligned_dir / f"shot_{snum:02d}.png"
        im_al.save(out_path, optimize=True)

        arr = np.array(im_al, dtype=np.float32)
        luma = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]

        if args.style == "documentary":
            title_roi = luma[190:290, 720:1200]
            title_luma = float(np.mean(title_roi))
            rec_col = "#1E1B18" if abs(27.0 - title_luma) > abs(240.0 - title_luma) else "#F5F1E8"
            rec = {
                "shot": snum,
                "style": "documentary",
                "title_zone_luma": round(title_luma, 1),
                "recommended_color": rec_col,
                "detected_apex": round(det_apex, 1),
                "applied_dy": dy,
                "status": "OK",
            }
            badge_bg = (15, 15, 15)
            badge_txt = f"#{snum:02d} tL:{int(title_luma)} dy:{dy:+d}"
        else:
            top_luma = float(np.mean(luma[: int(TARGET_H * 0.38), :]))
            pol_ok = (top_luma <= 95.0) if pol == "DARK" else (top_luma >= 135.0)
            if not pol_ok:
                flagged.append(snum)
            rec = {
                "shot": snum,
                "style": "minimalist",
                "polarity": pol,
                "top_luma": round(top_luma, 1),
                "polarity_ok": pol_ok,
                "detected_apex": round(det_apex, 1),
                "applied_dy": dy,
                "status": "OK" if pol_ok else "POLARITY_FLAG",
            }
            badge_bg = (160, 20, 20) if not pol_ok else (15, 15, 15)
            badge_txt = f"#{snum:02d} {pol[0]} L:{int(top_luma)} dy:{dy:+d}"

        report.append(rec)

        r, c = divmod(idx, cols)
        ox, oy = c * tw, r * th
        sheet.paste(im_al.resize((tw, th), Image.Resampling.LANCZOS), (ox, oy))
        if not (args.style == "documentary" and is_final):
            draw.line([(ox + px, oy + py) for px, py in arc_pts], fill=(255, 45, 45), width=2)
        draw.rectangle([ox + 4, oy + 4, ox + 265, oy + 28], fill=badge_bg)
        draw.text((ox + 8, oy + 6), badge_txt, fill=(255, 245, 205), font=font)

    contact_out = review_dir / "stills_contact.jpg"
    sheet.save(contact_out, quality=92)
    (review_dir / "qc_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Aligned {n_shots} shots ({args.style}) -> {aligned_dir}")
    print(f"Contact sheet ({cols}x{rows}) -> {contact_out}")
    if args.style == "minimalist":
        print(f"Polarity flags: {flagged}")


if __name__ == "__main__":
    main()

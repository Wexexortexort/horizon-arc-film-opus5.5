"""Render 4x supersampled curved serif and frameless Songti overlays for N shots."""

import argparse
import json
import math
import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SCALE = 4
W1, H1 = 1920, 1080
W4, H4 = W1 * SCALE, H1 * SCALE
APEX_X = 960.0
CENTER_Y = 2748.0
R_TEXT = 2228.0


def resolve_font(custom: str | None, candidates: list[str], size: int, weight: int | None = None) -> ImageFont.FreeTypeFont:
    for p in ([custom] if custom else []) + candidates:
        if p and os.path.exists(p):
            try:
                f = ImageFont.truetype(p, size)
                if weight is not None and hasattr(f, "set_variation_by_axes"):
                    try:
                        f.set_variation_by_axes([weight])
                    except Exception:
                        pass
                return f
            except Exception:
                pass
    raise FileNotFoundError(f"Could not locate any usable font among: {candidates}")


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def draw_tracked_centered(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    cx: float,
    baseline_y: float,
    tracking_px: float,
    fill: tuple[int, int, int, int],
) -> None:
    if not text:
        return
    advances = [font.getlength(text[: i + 1]) - font.getlength(text[:i]) for i in range(len(text))]
    total_w = sum(advances) + tracking_px * max(0, len(text) - 1)
    x = cx - 0.5 * total_w
    for ch, adv in zip(text, advances):
        draw.text((x, baseline_y), ch, font=font, fill=fill, anchor="ls")
        x += adv + tracking_px


def render_arc_text_4x(canvas: Image.Image, text: str, font: ImageFont.FreeTypeFont, rgba: tuple[int, int, int, int], font_size_1080: int) -> None:
    cx4, cy4, r4 = APEX_X * SCALE, CENTER_Y * SCALE, R_TEXT * SCALE
    total_w = font.getlength(text)
    tile_sz = int(font_size_1080 * SCALE * 2.6)
    half = tile_sz // 2

    for i, ch in enumerate(text):
        x0 = font.getlength(text[:i])
        x1 = font.getlength(text[: i + 1])
        if ch == " ":
            continue
        adv = x1 - x0
        s_mid = 0.5 * (x0 + x1) - 0.5 * total_w
        theta = s_mid / r4

        tile = Image.new("RGBA", (tile_sz, tile_sz), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text((half - 0.5 * adv, half), ch, font=font, fill=rgba, anchor="ls")
        rot = tile.rotate(-math.degrees(theta), resample=Image.Resampling.BICUBIC, expand=False)

        px = cx4 + r4 * math.sin(theta)
        py = cy4 - r4 * math.cos(theta)
        canvas.alpha_composite(rot, dest=(int(round(px - half)), int(round(py - half))))


def make_bottom_feather_1080() -> Image.Image:
    arr = np.zeros((H1, W1, 4), dtype=np.uint8)
    y_start = 860
    span = H1 - y_start
    ys = np.arange(y_start, H1, dtype=np.float32)
    t = (ys - y_start) / float(span)
    alphas = np.clip(255.0 * 0.64 * (t ** 2.2), 0, 255).astype(np.uint8)
    arr[y_start:H1, :, 0] = 8
    arr[y_start:H1, :, 1] = 7
    arr[y_start:H1, :, 2] = 6
    arr[y_start:H1, :, 3] = alphas[:, None]
    return Image.fromarray(arr, mode="RGBA")


def pick_best_doc_color(still_p: Path, cx_1080: int, by_1080: int) -> tuple[str, float]:
    if not still_p.exists():
        return "#F5F1E8", 999.0
    arr = np.array(Image.open(still_p).convert("RGB"), dtype=np.float32)
    x0, x1 = max(0, cx_1080 - 220), min(W1, cx_1080 + 220)
    y0, y1 = max(0, by_1080 - 50), min(H1, by_1080 + 40)
    roi = arr[y0:y1, x0:x1]
    bg_l = float(np.mean(0.299 * roi[:, :, 0] + 0.587 * roi[:, :, 1] + 0.114 * roi[:, :, 2]))
    d_ink, d_ivory = abs(27.0 - bg_l), abs(240.0 - bg_l)
    return ("#1E1B18", d_ink) if d_ink > d_ivory else ("#F5F1E8", d_ivory)


def main() -> None:
    ap = argparse.ArgumentParser(description="Render 4x supersampled overlays for N shots")
    ap.add_argument("--project", required=True, help="Project directory")
    ap.add_argument(
        "--style",
        choices=["minimalist", "documentary"],
        default="minimalist",
        help="minimalist (curved serif + optional bottom Songti) or documentary (single-axis Songti)",
    )
    ap.add_argument("--en-font", default=None, help="Path to English serif TTF/OTF")
    ap.add_argument("--cn-font", default=None, help="Path to CJK Songti TTF/OTF/TTC")
    args = ap.parse_args()

    project = Path(args.project).resolve()
    sb = json.loads((project / "storyboard" / "storyboard.json").read_text(encoding="utf-8"))
    aligned_dir = project / "assets" / "stills_aligned"
    overlay_dir = project / "assets" / "overlays"
    overlay_dir.mkdir(parents=True, exist_ok=True)

    en_candidates = [
        r"C:\Windows\Fonts\georgia.ttf",
        "/System/Library/Fonts/Supplemental/Georgia.ttf",
        "/Library/Fonts/Georgia.ttf",
        r"C:\Windows\Fonts\times.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ]
    cn_candidates = [
        r"C:\Windows\Fonts\NotoSerifSC-VF.ttf",
        r"C:\Windows\Fonts\Source Han Serif SC Heavy (TrueType).ttf",
        "/System/Library/Fonts/Supplemental/Songti.ttc",
        "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc",
        r"C:\Windows\Fonts\simsun.ttc",
    ]

    if args.style == "documentary":
        f_doc = resolve_font(args.cn_font, cn_candidates, 42 * SCALE, weight=420)
        f_doc_main = resolve_font(args.cn_font, cn_candidates, 74 * SCALE, weight=450)
        f_doc_sub = resolve_font(args.cn_font, cn_candidates, 26 * SCALE, weight=360)

        n_shots = len(sb)
        contrast_warnings = []
        for idx, item in enumerate(sb):
            snum = int(item["shot"])
            is_final = idx == n_shots - 1
            still_p = aligned_dir / f"shot_{snum:02d}.png"

            pos = item.get("title_pos")
            if pos and len(pos) == 2:
                cx_1, by_1 = int(pos[0]), int(pos[1])
            elif is_final:
                cx_1, by_1 = 960, 270
            else:
                cx_1, by_1 = 960, 243

            col_hex, delta = pick_best_doc_color(still_p, cx_1, by_1)
            if delta < 65.0:
                contrast_warnings.append((snum, col_hex, round(delta, 1)))
            rgb = hex_to_rgb(col_hex)
            is_light = col_hex.upper() == "#F5F1E8"

            canvas4 = Image.new("RGBA", (W4, H4), (0, 0, 0, 0))
            d4 = ImageDraw.Draw(canvas4)

            if not is_final:
                txt = (item.get("title_cn") or item.get("caption") or item.get("location_cn") or "").strip()
                if txt:
                    cx, by = cx_1 * SCALE, by_1 * SCALE
                    if is_light:
                        halo = Image.new("RGBA", (W4, H4), (0, 0, 0, 0))
                        hd = ImageDraw.Draw(halo)
                        draw_tracked_centered(hd, txt, f_doc, cx, by + 2 * SCALE, 10 * SCALE, (10, 9, 8, 135))
                        canvas4.alpha_composite(halo.filter(ImageFilter.GaussianBlur(radius=6 * SCALE)))
                    draw_tracked_centered(d4, txt, f_doc, cx, by, 10 * SCALE, (*rgb, 245))
            else:
                main_t = (item.get("outro_title_cn") or item.get("title_cn") or "万象").strip()
                sub_t = (item.get("outro_subtitle_cn") or item.get("subtitle_cn") or "").strip()
                if is_light:
                    halo = Image.new("RGBA", (W4, H4), (0, 0, 0, 0))
                    hd = ImageDraw.Draw(halo)
                    draw_tracked_centered(hd, main_t, f_doc_main, 960 * SCALE, 254 * SCALE + 2 * SCALE, 28 * SCALE, (10, 9, 8, 135))
                    if sub_t:
                        draw_tracked_centered(hd, sub_t, f_doc_sub, 960 * SCALE, 336 * SCALE + 2 * SCALE, 10 * SCALE, (10, 9, 8, 125))
                    canvas4.alpha_composite(halo.filter(ImageFilter.GaussianBlur(radius=6 * SCALE)))
                draw_tracked_centered(d4, main_t, f_doc_main, 960 * SCALE, 254 * SCALE, 28 * SCALE, (*rgb, 245))
                if sub_t:
                    draw_tracked_centered(d4, sub_t, f_doc_sub, 960 * SCALE, 336 * SCALE, 10 * SCALE, (*rgb, 224))

            out_1080 = canvas4.resize((W1, H1), Image.Resampling.LANCZOS)
            out_1080.save(overlay_dir / f"overlay_{snum:02d}.png", optimize=True)

        print(f"Rendered {n_shots} documentary single-axis Songti overlays -> {overlay_dir}")
        if contrast_warnings:
            print("CONTRAST WARNINGS (delta < 65):", contrast_warnings)
        else:
            print("All documentary contrast checks passed (delta >= 65).")
        return

    # Minimalist Mode A: validate English serif font upfront
    en_font_path = next((p for p in ([args.en_font] if args.en_font else []) + en_candidates if p and os.path.exists(p)), None)
    if not en_font_path:
        raise FileNotFoundError("No English serif font found; specify --en-font")

    bottom_grad = make_bottom_feather_1080()
    songti_cap = resolve_font(args.cn_font, cn_candidates, 28 * SCALE, weight=400)
    songti_outro = resolve_font(args.cn_font, cn_candidates, 28 * SCALE, weight=350)

    n_shots = len(sb)
    contrast_warnings = []

    for idx, item in enumerate(sb):
        snum = int(item["shot"])
        is_final = idx == n_shots - 1
        canvas4 = Image.new("RGBA", (W4, H4), (0, 0, 0, 0))
        draw4 = ImageDraw.Draw(canvas4)

        if not is_final:
            word = (item.get("overlay_word") or "").strip()
            if word:
                sz = int(item.get("overlay_size_px") or 90)
                col_hex = item.get("overlay_color") or ("#F4EFE6" if item["polarity"] == "DARK" else "#1B1917")
                rgb = hex_to_rgb(col_hex)
                alpha = 240 if item["polarity"] == "DARK" else 235
                f_arc = ImageFont.truetype(en_font_path, sz * SCALE)
                render_arc_text_4x(canvas4, word, f_arc, (*rgb, alpha), sz)

                still_p = aligned_dir / f"shot_{snum:02d}.png"
                if still_p.exists():
                    arr = np.array(Image.open(still_p).convert("RGB"), dtype=np.float32)
                    roi = arr[360:535, 640:1280]
                    bg_l = float(np.mean(0.299 * roi[:, :, 0] + 0.587 * roi[:, :, 1] + 0.114 * roi[:, :, 2]))
                    txt_l = 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]
                    if abs(txt_l - bg_l) < 70.0:
                        contrast_warnings.append((snum, word, round(bg_l, 1), round(txt_l, 1)))

            text_1080 = canvas4.resize((W1, H1), Image.Resampling.LANCZOS)

            cap4 = Image.new("RGBA", (W4, H4), (0, 0, 0, 0))
            cap_draw4 = ImageDraw.Draw(cap4)
            cap_text = (item.get("caption") or item.get("location_cn") or "").strip()
            if cap_text:
                draw_tracked_centered(cap_draw4, cap_text, songti_cap, 960 * SCALE, 1032 * SCALE + 4, 13 * SCALE, (0, 0, 0, 110))
                draw_tracked_centered(cap_draw4, cap_text, songti_cap, 960 * SCALE, 1032 * SCALE, 13 * SCALE, (244, 239, 230, 240))
            cap_1080 = cap4.resize((W1, H1), Image.Resampling.LANCZOS)

            if cap_text:
                out_1080 = bottom_grad.copy()
                out_1080.alpha_composite(text_1080)
                out_1080.alpha_composite(cap_1080)
            else:
                out_1080 = text_1080
        else:
            title_en = (item.get("outro_title_en") or item.get("overlay_word") or "Horizon").strip()
            title_cn = (item.get("outro_title_cn") or "").strip()
            sz = int(item.get("overlay_size_px") or 84)
            col_hex = item.get("overlay_color") or ("#F4EFE6" if item["polarity"] == "DARK" else "#1B1917")
            rgb = hex_to_rgb(col_hex)
            f_en = ImageFont.truetype(en_font_path, sz * SCALE)

            draw_tracked_centered(draw4, title_en, f_en, 960 * SCALE, 304 * SCALE, 5 * SCALE, (*rgb, 235))
            if title_cn:
                draw_tracked_centered(draw4, title_cn, songti_outro, 960 * SCALE, 398 * SCALE, 14 * SCALE, (*rgb, 212))
            out_1080 = canvas4.resize((W1, H1), Image.Resampling.LANCZOS)

        out_1080.save(overlay_dir / f"overlay_{snum:02d}.png", optimize=True)

    print(f"Rendered {n_shots} overlays -> {overlay_dir}")
    if contrast_warnings:
        print("CONTRAST WARNINGS (delta < 70):", contrast_warnings)
    else:
        print("All text contrast checks passed (delta >= 70).")


if __name__ == "__main__":
    main()

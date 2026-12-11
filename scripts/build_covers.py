"""Compose 16:9 landscape (1920x1080) and 3:4 vertical (1056x1408) cinema poster covers."""

import argparse
import os
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SCALE = 4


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
    raise FileNotFoundError(f"No font found among: {candidates}")


def draw_tracked_centered(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    cx: float,
    baseline_y: float,
    tracking: float,
    fill: tuple[int, int, int, int],
) -> None:
    if not text:
        return
    advs = [font.getlength(text[: i + 1]) - font.getlength(text[:i]) for i in range(len(text))]
    total_w = sum(advs) + tracking * max(0, len(text) - 1)
    x = cx - 0.5 * total_w
    for ch, adv in zip(text, advs):
        draw.text((x, baseline_y), ch, font=font, fill=fill, anchor="ls")
        x += adv + tracking


def fit_cover(im: Image.Image, target_w: int, target_h: int) -> Image.Image:
    w, h = im.size
    target_ar = target_w / float(target_h)
    cur_ar = w / float(h)
    if cur_ar > target_ar:
        nw = int(round(h * target_ar))
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    elif cur_ar < target_ar:
        nh = int(round(w / target_ar))
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((target_w, target_h), Image.Resampling.LANCZOS)


def apply_film_finish(src_png: Path, dst_png: Path) -> None:
    vf = (
        "curves=m='0/0.02 0.25/0.24 0.5/0.51 0.75/0.77 1/0.97',"
        "vignette=angle=PI/5.4:mode=forward,"
        "noise=c0s=6:c0f=u:c1s=3:c1f=u"
    )
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", str(src_png), "-vf", vf, str(dst_png)])


def main() -> None:
    ap = argparse.ArgumentParser(description="Build 16:9 and 3:4 cinema poster covers")
    ap.add_argument("--project", required=True, help="Project directory")
    ap.add_argument("--base-16x9", default="", help="16:9 clean artwork path")
    ap.add_argument("--base-3x4", default="", help="3:4 clean artwork path")
    ap.add_argument("--title-en", required=True, help="Main English title")
    ap.add_argument("--title-cn", default="", help="Secondary / CJK title (e.g. '万 象 弧 线')")
    ap.add_argument("--tagline", default="", help="Short subtitle tagline")
    ap.add_argument("--slogan", default="THERE'S MORE TO DISCOVER", help="Small uppercase English slogan")
    ap.add_argument("--dark-text", action="store_true", help="Use soft ink text for bright skies (default ivory)")
    ap.add_argument("--en-font", default=None, help="English serif font path")
    ap.add_argument("--cn-font", default=None, help="CJK Songti font path")
    args = ap.parse_args()

    if not args.base_16x9 and not args.base_3x4:
        raise ValueError("Provide at least one of --base-16x9 or --base-3x4")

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

    exports_dir = Path(args.project).resolve() / "exports"
    exports_dir.mkdir(parents=True, exist_ok=True)

    primary = (27, 25, 23, 235) if args.dark_text else (244, 239, 230, 240)
    secondary = (45, 41, 38, 200) if args.dark_text else (230, 224, 212, 205)

    if args.base_16x9:
        W, H = 1920, 1080
        base = fit_cover(Image.open(args.base_16x9).convert("RGBA"), W, H)
        ov4 = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
        d4 = ImageDraw.Draw(ov4)

        f_en = resolve_font(args.en_font, en_candidates, 94 * SCALE)
        f_cn = resolve_font(args.cn_font, cn_candidates, 38 * SCALE, weight=400)
        f_sub = resolve_font(args.cn_font, cn_candidates, 22 * SCALE, weight=320)

        draw_tracked_centered(d4, args.title_en, f_en, 960 * SCALE, 238 * SCALE, 8 * SCALE, primary)
        if args.title_cn:
            draw_tracked_centered(d4, args.title_cn, f_cn, 960 * SCALE, 316 * SCALE, 18 * SCALE, primary)
        if args.tagline:
            draw_tracked_centered(d4, args.tagline, f_sub, 960 * SCALE, 370 * SCALE, 14 * SCALE, secondary)

        comp = Image.alpha_composite(base, ov4.resize((W, H), Image.Resampling.LANCZOS)).convert("RGB")
        tmp = exports_dir / "_tmp_cover_16x9.png"
        out = exports_dir / "cover_16x9_landscape.png"
        comp.save(tmp)
        apply_film_finish(tmp, out)
        tmp.unlink(missing_ok=True)
        print(f"Exported 16:9 cover -> {out}")

    if args.base_3x4:
        W, H = 1056, 1408
        base = fit_cover(Image.open(args.base_3x4).convert("RGBA"), W, H)
        ov4 = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
        d4 = ImageDraw.Draw(ov4)

        f_cn = resolve_font(args.cn_font, cn_candidates, 54 * SCALE, weight=450)
        f_en = resolve_font(args.en_font, en_candidates, 66 * SCALE)
        f_tag = resolve_font(args.en_font, en_candidates, 18 * SCALE)
        f_bot = resolve_font(args.cn_font, cn_candidates, 22 * SCALE, weight=350)

        if args.title_cn:
            draw_tracked_centered(d4, args.title_cn, f_cn, 528 * SCALE, 250 * SCALE, 20 * SCALE, primary)
        draw_tracked_centered(d4, args.title_en, f_en, 528 * SCALE, 342 * SCALE, 6 * SCALE, primary)
        if args.slogan:
            draw_tracked_centered(d4, args.slogan, f_tag, 528 * SCALE, 396 * SCALE, 5 * SCALE, secondary)
        if args.tagline:
            draw_tracked_centered(d4, args.tagline, f_bot, 528 * SCALE, 1322 * SCALE, 14 * SCALE, secondary)

        comp = Image.alpha_composite(base, ov4.resize((W, H), Image.Resampling.LANCZOS)).convert("RGB")
        tmp = exports_dir / "_tmp_cover_3x4.png"
        out = exports_dir / "cover_3x4_vertical.png"
        comp.save(tmp)
        apply_film_finish(tmp, out)
        tmp.unlink(missing_ok=True)
        print(f"Exported 3:4 cover -> {out}")


if __name__ == "__main__":
    main()

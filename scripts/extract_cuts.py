"""Generate preset 4-tier cut timelines or extract cuts/audio from a reference video."""

import argparse
import json
import shutil
import subprocess
from pathlib import Path

import numpy as np

SKILL_DIR = Path(__file__).resolve().parent.parent
RESOURCES_DIR = SKILL_DIR / "resources"

# Parametric 4-tier presets at 24fps (even shot counts for DARK #01 -> BRIGHT outro)
PRESET_FRAMES = {
    # ~15.0s, 22 shots, 360 frames
    "15s": [
        48, 22, 22, 22, 12, 12, 12, 12,
        20, 11, 6, 6, 20, 11, 11, 5, 5, 5, 5, 5, 10, 78,
    ],
    # 36.0s, 52 shots, 864 frames
    "36s": [
        64, 28, 28, 28, 28, 28,
        15, 14, 15, 14, 15, 14, 15, 14, 15, 14, 15, 14,
        28, 15, 14, 8, 8, 28, 14, 14, 15, 14, 14, 14,
        26, 14, 14, 14, 14, 14,
        7, 7, 6, 6, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 13, 120,
    ],
}


def build_cuts_from_frame_counts(frame_counts: list[int]) -> list[dict]:
    cuts = []
    cursor = 0
    for idx, nframes in enumerate(frame_counts, 1):
        end_f = cursor + nframes - 1
        cuts.append(
            {
                "shot": idx,
                "start_frame": cursor,
                "end_frame": end_f,
                "frames": nframes,
                "start_sec": round(cursor / 24.0, 4),
                "end_sec": round((cursor + nframes) / 24.0, 4),
                "dur_sec": round(nframes / 24.0, 4),
                "mid_frame": cursor + nframes // 2,
            }
        )
        cursor += nframes
    return cuts


def ensure_project_dirs(project: Path) -> None:
    for sub in (
        "reference",
        "audio",
        "storyboard",
        "assets/stills_raw",
        "assets/stills_aligned",
        "assets/i2v_inputs",
        "assets/clips_motion",
        "assets/overlays",
        "review/preview_frames",
        "exports",
    ):
        (project / sub).mkdir(parents=True, exist_ok=True)


def extract_from_video(ref_video: Path, project: Path, mae_thresh: float) -> list[dict]:
    audio_out = project / "audio" / "bgm.m4a"
    subprocess.check_call(
        [
            "ffmpeg", "-v", "error", "-y", "-i", str(ref_video),
            "-vn", "-map", "0:a:0", "-c:a", "copy", "-map_metadata", "-1",
            str(audio_out),
        ]
    )

    w, h = 320, 180
    raw = subprocess.check_output(
        [
            "ffmpeg", "-v", "error", "-i", str(ref_video),
            "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-vf", f"fps=24,scale={w}:{h}", "-",
        ]
    )
    n_frames = len(raw) // (w * h * 3)
    frames = np.frombuffer(raw[: n_frames * w * h * 3], dtype=np.uint8).reshape((n_frames, h, w, 3)).astype(np.float32)

    cut_starts = [0]
    for i in range(1, n_frames):
        mae = float(np.mean(np.abs(frames[i] - frames[i - 1])))
        if mae > mae_thresh:
            cut_starts.append(i)

    counts = [
        (cut_starts[i + 1] if i + 1 < len(cut_starts) else n_frames) - cut_starts[i]
        for i in range(len(cut_starts))
    ]
    return build_cuts_from_frame_counts(counts)


def main() -> None:
    ap = argparse.ArgumentParser(description="Initialize project and generate/extract cut timeline")
    ap.add_argument("--project", required=True, help="Target project directory")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--preset", choices=["15s", "24s", "36s"], help="Parametric tempo preset")
    mode.add_argument("--from-video", help="Reference MP4 to extract audio & frame cuts")
    ap.add_argument("--audio", help="Optional custom audio path to copy into audio/bgm.*")
    ap.add_argument("--mae-thresh", type=float, default=38.0, help="Cut detection MAE threshold")
    args = ap.parse_args()

    project = Path(args.project).resolve()
    ensure_project_dirs(project)

    if args.from_video:
        cuts = extract_from_video(Path(args.from_video), project, args.mae_thresh)
    elif args.preset == "24s":
        cuts = json.loads((RESOURCES_DIR / "default_cuts_36.json").read_text(encoding="utf-8"))
        if not args.audio:
            shutil.copy2(RESOURCES_DIR / "default_bgm.m4a", project / "audio" / "bgm.m4a")
    else:
        cuts = build_cuts_from_frame_counts(PRESET_FRAMES[args.preset])

    if args.audio:
        src_audio = Path(args.audio)
        dst_audio = project / "audio" / f"bgm{src_audio.suffix or '.m4a'}"
        shutil.copy2(src_audio, dst_audio)

    cuts_out = project / "reference" / "cuts.json"
    cuts_out.write_text(json.dumps(cuts, indent=2), encoding="utf-8")
    total_f = sum(c["frames"] for c in cuts)
    print(f"Wrote {len(cuts)} shots ({total_f} frames / {total_f / 24.0:.2f}s) -> {cuts_out}")


if __name__ == "__main__":
    main()

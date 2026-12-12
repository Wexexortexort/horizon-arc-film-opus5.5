"""Assemble N-shot frame-accurate 24fps 1080p film with post-text optical finish and cut-drift verifier."""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np


def resolve_audio(project: Path, explicit: str | None) -> Path:
    if explicit:
        p = Path(explicit)
        if not p.exists():
            raise FileNotFoundError(f"Audio file not found: {p}")
        return p
    for ext in (".m4a", ".mp3", ".wav", ".aac", ".flac"):
        cand = project / "audio" / f"bgm{ext}"
        if cand.exists():
            return cand
    audio_dir = project / "audio"
    for p in sorted(audio_dir.iterdir()):
        if p.is_file():
            return p
    raise FileNotFoundError(f"No audio track found in {audio_dir}")


def render_shot_clip(
    shot_num: int,
    is_final_shot: bool,
    frames: int,
    visual_path: Path,
    is_video: bool,
    breathing_push: bool,
    overlay_path: Path,
    out_clip: Path,
) -> None:
    dur = frames / 24.0
    if is_video:
        base_chain = (
            "[0:v]fps=24,tpad=stop_mode=clone:stop_duration=1,"
            "scale=1920:1080:flags=lanczos:force_original_aspect_ratio=increase,"
            "crop=1920:1080,setsar=1[bg]"
        )
        in_args = ["-i", str(visual_path)]
    elif breathing_push:
        z_end = 1.025 if frames >= 20 else 1.015
        den = max(1, frames - 1)
        base_chain = (
            f"[0:v]scale=3840:2160,"
            f"zoompan=z='1+({z_end - 1:.4f})*on/{den}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={frames}:s=1920x1080:fps=24,setsar=1[bg]"
        )
        in_args = ["-loop", "1", "-framerate", "24", "-t", f"{dur + 0.5:.4f}", "-i", str(visual_path)]
    else:
        base_chain = "[0:v]setsar=1[bg]"
        in_args = ["-loop", "1", "-framerate", "24", "-t", f"{dur + 0.5:.4f}", "-i", str(visual_path)]

    if is_final_shot:
        ov_chain = "[1:v]format=rgba,fade=t=in:st=0.125:d=0.5:alpha=1[ov]"
    else:
        ov_chain = "[1:v]format=rgba[ov]"

    filter_complex = f"{base_chain};{ov_chain};[bg][ov]overlay=0:0:shortest=1:format=auto[v]"

    subprocess.check_call(
        [
            "ffmpeg", "-v", "error", "-y",
            *in_args,
            "-loop", "1", "-framerate", "24", "-t", f"{dur + 0.5:.4f}", "-i", str(overlay_path),
            "-filter_complex", filter_complex,
            "-map", "[v]",
            "-r", "24",
            "-frames:v", str(frames),
            "-c:v", "libx264", "-crf", "10", "-preset", "medium", "-pix_fmt", "yuv420p",
            str(out_clip),
        ]
    )


def verify_output(mp4: Path, cuts: list[dict], cut_mae_thresh: float = 15.0) -> None:
    v_info = json.loads(
        subprocess.check_output(
            [
                "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
                "-show_entries", "stream=width,height,r_frame_rate,nb_read_packets,duration",
                "-of", "json", str(mp4),
            ],
            text=True,
        )
    )["streams"][0]
    a_info = json.loads(
        subprocess.check_output(
            [
                "ffprobe", "-v", "error", "-select_streams", "a:0",
                "-show_entries", "stream=codec_name,sample_rate,channels,duration",
                "-of", "json", str(mp4),
            ],
            text=True,
        )
    )["streams"][0]

    expected_total = sum(int(c["frames"]) for c in cuts)
    assert int(v_info["width"]) == 1920 and int(v_info["height"]) == 1080, f"Bad resolution: {v_info}"
    assert v_info["r_frame_rate"] == "24/1", f"Bad fps: {v_info}"
    assert int(v_info["nb_read_packets"]) == expected_total, f"Frame count mismatch: {v_info['nb_read_packets']} != {expected_total}"

    w, h = 320, 180
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "rawvideo", "-pix_fmt", "rgb24", "-vf", f"scale={w}:{h}", "-"]
    )
    n_frames = len(raw) // (w * h * 3)
    frames = np.frombuffer(raw[: n_frames * w * h * 3], dtype=np.uint8).reshape((n_frames, h, w, 3)).astype(np.float32)

    expected_starts = [int(c["start_frame"]) for c in cuts[1:]]
    maes = [float(np.mean(np.abs(frames[i] - frames[i - 1]))) for i in range(1, n_frames)]
    cut_maes = [maes[s - 1] for s in expected_starts] if expected_starts else [0.0]
    assert min(cut_maes) > cut_mae_thresh, f"Cut drift or weak cut detected! min_cut_MAE={min(cut_maes):.2f}"

    print(f"Verified Video: {v_info['width']}x{v_info['height']} @ {v_info['r_frame_rate']}, {n_frames} frames ({v_info['duration']}s)")
    print(f"Verified Audio: {a_info['codec_name']} {a_info['sample_rate']}Hz {a_info['channels']}ch ({a_info['duration']}s)")
    print(f"Cut Audit: 0-FRAME DRIFT across all {len(expected_starts)} cuts (min cut MAE={min(cut_maes):.2f})")


def main() -> None:
    ap = argparse.ArgumentParser(description="Assemble frame-accurate N-shot horizon-arc film")
    ap.add_argument("--project", required=True, help="Project directory")
    ap.add_argument("--mode", choices=["static", "final"], default="static")
    ap.add_argument(
        "--style",
        choices=["minimalist", "documentary"],
        default="minimalist",
        help="minimalist (classic Opus 5.5) or documentary (gentle grading + auto breathing push)",
    )
    ap.add_argument("--breathing-push", action="store_true", help="Enable 1.00->1.02 micro-push on still cuts")
    ap.add_argument("--audio", default=None, help="Optional explicit audio path")
    ap.add_argument("--out", default="", help="Optional output filename under exports/")
    ap.add_argument("--verify", action="store_true", help="Verify stream specs & 0-frame cut drift")
    args = ap.parse_args()

    breathing = args.breathing_push or (args.style == "documentary")

    project = Path(args.project).resolve()
    cuts = json.loads((project / "reference" / "cuts.json").read_text(encoding="utf-8"))
    total_frames = sum(int(c["frames"]) for c in cuts)

    aligned_dir = project / "assets" / "stills_aligned"
    clips_dir = project / "assets" / "clips_motion"
    overlay_dir = project / "assets" / "overlays"
    exports_dir = project / "exports"
    exports_dir.mkdir(parents=True, exist_ok=True)
    work_dir = project / "review" / f"work_{args.mode}"
    work_dir.mkdir(parents=True, exist_ok=True)

    audio_path = resolve_audio(project, args.audio)

    clip_paths = []
    n_shots = len(cuts)
    for idx, c in enumerate(cuts):
        snum = int(c["shot"])
        nframes = int(c["frames"])
        still_p = aligned_dir / f"shot_{snum:02d}.png"
        vid_p = clips_dir / f"shot_{snum:02d}.mp4"
        ov_p = overlay_dir / f"overlay_{snum:02d}.png"
        if not still_p.exists():
            raise FileNotFoundError(f"Missing aligned still: {still_p}")
        if not ov_p.exists():
            raise FileNotFoundError(f"Missing overlay: {ov_p}")

        use_vid = args.mode == "final" and vid_p.exists()
        visual = vid_p if use_vid else still_p
        out_clip = work_dir / f"clip_{snum:02d}.mp4"
        render_shot_clip(snum, idx == n_shots - 1, nframes, visual, use_vid, breathing, ov_p, out_clip)
        clip_paths.append(out_clip)

    concat_txt = work_dir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in clip_paths) + "\n", encoding="utf-8")

    default_name = "preview_static.mp4" if args.mode == "static" else "film_final.mp4"
    final_out = exports_dir / (args.out.strip() or default_name)

    if args.style == "documentary":
        post_vf = (
            "curves=m='0/0.015 0.25/0.24 0.5/0.51 0.75/0.77 1/0.98',"
            "vignette=angle=PI/5.6:mode=forward,"
            "noise=c0s=5:c0f=t+u:c1s=2:c1f=t+u,"
            "format=yuv420p"
        )
    else:
        post_vf = (
            "curves=m='0/0.02 0.25/0.24 0.5/0.51 0.75/0.77 1/0.97',"
            "vignette=angle=PI/5.2:mode=forward,"
            "noise=c0s=7:c0f=t+u:c1s=3:c1f=t+u,"
            "format=yuv420p"
        )

    subprocess.check_call(
        [
            "ffmpeg", "-v", "error", "-y",
            "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-i", str(audio_path),
            "-vf", post_vf,
            "-map", "0:v:0", "-map", "1:a:0",
            "-r", "24",
            "-frames:v", str(total_frames),
            "-c:v", "libx264", "-profile:v", "high", "-level", "4.1",
            "-crf", "16", "-preset", "slow",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
            "-movflags", "+faststart",
            str(final_out),
        ]
    )
    print(f"Exported {final_out}")

    if args.verify:
        verify_output(final_out, cuts, cut_mae_thresh=15.0)


if __name__ == "__main__":
    main()

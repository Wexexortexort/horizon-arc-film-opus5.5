# Pacing Architecture & 3-Way Music Workflow

## 1. The Four-Tier Acceleration Grammar (Opus 5.5 Lineage)

The emotional momentum comes from accelerating cut frequency while keeping the centered horizon arc completely locked, followed by a sudden calm release on the closing mirror frame:

| Phase | Typical Single-Shot Duration | Visual & Typographic Role |
|---|---|---|
| **Tier 1 · Intro Hold** | `2.0s–2.5s` (`48–60f`) | Establishes the convex horizon motif and tactile film mood |
| **Tier 2 · Slow Rhythmic Set-Up** | `1.0s` (`24–25f`) | Locks in alternating `DARK ↔ BRIGHT` contrast & macro ↔ grand scale shifts |
| **Tier 3 · Double-Time Sweep** | `0.45s–0.55s` (`11–14f`) | High-density thematic sweep (craft, heritage, industry, nature, cuisine) with no center English text |
| **Tier 4 · Progressive Slogan & Breathing Accents** | `1.0s` anchors + `0.46s–0.58s` steps (`24–25f` → `11–14f`) | Curved serif slogan enters & scales up per cut (`Beat 1` → `Beat 2` → `Beat 3`, with optional 0.25s bursts) |
| **Tier 5 · Rapid Strobe Climax** | `0.21s–0.25s` (`5–6f`) | Maximum luminance alternation at peak slogan size (`discover`), ending on a brief `0.46s` (`11f`) crest hold |
| **Tier 6 · Poetic Mirror Outro** | `3.5s–4.5s` (`84–108f`) | Sudden release into stillness; curved water-mirror horizon, clean upper-sky title, zero bottom caption |

---

## 2. Duration & Shot-Count Presets (24fps)

`scripts/extract_cuts.py --preset <15s|24s|36s>` generates exact integer frame lists tailored to the density of the target theme:

| Preset | Total Duration | Shot Count | Total Frames | Best Suited For |
|---|---|---|---|---|
| **`15s` (Compact)** | `~15.0s` | `22` shots | `360f` | Product teasers, single craft stories, towns, or concise social reels |
| **`24s` (Classic Opus 5.5)** | `24.04s` | `36` shots | `577f` | **Default recommendation** — matches bundled `resources/default_bgm.m4a` 1:1 |
| **`36s` (Extended Showcase)** | `~36.0s` | `52` shots | `864f` | Mega-cities, multi-chapter brand retrospectives, or comprehensive anthologies |

> **Parity Rule**: Always keep the final total shot count **EVEN** (`22`, `36`, `52`, etc.) so Shot `#01` is `DARK` and the final Outro shot is `BRIGHT` (ideal for soft ink-black title typography over a pastel dawn sky).

---

## 3. Three-Way Music Decision Guide

Ask the user which music path they prefer during **Phase 0**:

1. **Option A — Bundled Default Soundtrack (`resources/default_bgm.m4a`)**
   - Best with the `24s / 36-shot` Classic preset. Ready out of the box with zero extra generation cost and guaranteed beat-to-cut lock (`577` frames).
2. **Option B — Agent-Arranged / Newly Generated Music**
   - Use when the user selects `15s` or `36s`, or requests a custom instrument palette (e.g., analog synth pulses, minimal piano, acoustic strings, traditional woodwinds + sub-bass).
   - Brief the music generator with explicit timestamp markers matching the chosen `cuts.json` phase boundaries (intro hold → slow build → double-time pulse → breathing hit → rapid percussion climax → sudden ambient tail).
3. **Option C — User-Provided Audio or Reference Video**
   - If the user supplies a reference video `.mp4`, run `scripts/extract_cuts.py --from-video <ref.mp4>` to extract lossless audio and reverse-engineer exact cut frames automatically.
   - If the user supplies a standalone audio track (`.mp3` / `.wav` / `.m4a`), align cut transitions to the audio's onset/transient peaks in `reference/cuts.json`.

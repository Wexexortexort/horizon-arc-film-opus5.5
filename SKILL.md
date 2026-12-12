---
name: horizon-arc-film-opus5.5
description: >-
  Create cinematic, minimalist horizon-arc montage short films (16:9, 24fps) for any
  theme — cities & cultural tourism, brand & product launches, craft & intangible heritage,
  gastronomy, architecture, nature, or conceptual art — inspired by the Claude Opus 5.5
  launch film visual grammar. Supports two visual modes: Mode A (Classic Minimalist
  Dark/Bright Polarity + curved English serif) and Mode B (Cinematic Documentary with
  real-world upper-half depth, color-flow chapters, living human subjects, single-axis
  Songti titles, and breathing micro-push), plus 35mm post-text optical grain and
  16:9 + 3:4 cinema poster covers.
---

# Horizon-Arc Film (`horizon-arc-film-opus5.5`)

A provider-agnostic, pure Python + FFmpeg production workflow for directing and assembling minimalist, 35mm cinema-grade short films inspired by the **Claude Opus 5.5 launch film** visual language — designed for **any visual theme**.

It locks down the **curved horizon anchor, rhythm grammar, 4× optical typography, and post-text 35mm film pipeline**, while letting users choose between two aesthetic modes (`minimalist` vs `documentary`), flexible duration/shot counts, 3-way music routing, and any image/video provider.

---

## Dual Aesthetic Modes (Choose in Phase 0)

| Dimension | Mode A · `minimalist` (Opus 5.5 Classic) | Mode B · `documentary` *(Recommended for Cities, Culture & Food)* |
|---|---|---|
| **Upper 50% Space** | Pure uncluttered solid void / pale mist (`top_luma <= 85` vs `>= 150`) | **Real-world environmental depth** (temple incense smoke, wooden table bokeh, twilight skyline, coastal tide, foliage) |
| **Color Progression** | Strict odd=`DARK` ↔ even=`BRIGHT` alternating polarity | **Smooth chapter color flow** (warm amber → coastal azure → emerald → stone gold → crimson climax → dusk finale) |
| **Living Subjects** | Pure horizon silhouettes only | **Human & living breakthroughs allowed** above the arc (craftspeople, dancers, monks, birds, passing ships) |
| **Typography** | Curved Georgia progressive slogan (`There's → more to → discover`) + optional bottom feathered Songti | **Single centered Songti axis (`y ≈ 22.5%`)** with auto dark/ivory contrast & soft Gaussian halo (zero English slogan, zero bottom black bar) |
| **Alignment & Motion** | Full `R=2200px` apex lock (`dy <= 110px`); selective I2V + 0-credit optical light sweep | Gentle zoom-crop alignment (`dy <= 44px`, zero edge streaks) + high-ratio I2V + `1.00→1.02` **breathing micro-push** on fast cuts |
| **Closing Structure** | Poetic water-mirror horizon or opening loop | Independent poetic monument / dawn-to-dusk culmination (or thematic loop) |

---

## Core Non-Negotiable Visual Rules

1. **Shared Convex Horizon Anchor (`R = 2200px` @ 1080p)**:
   - Every shot before the finale places its primary foreground edge along one wide, shallow convex circular arc: **apex near `x = 50%` (`960px`), `y = 50.5%` (`546px`)**, curving smoothly downward toward `~71%` (`768px`) at left and right edges.
   - Even in `documentary` mode, keep the **title zone (`y ≈ 18%–28%`)** readable and free of clashing clutter, using per-shot `title_pos` overrides whenever a human crown, hat, or statue sits near center.
2. **Scale & Subject Interweaving (Zero Repetition)**:
   - Alternate tactile close-ups (vessels, cuisine, craft hands, raw materials) with wide silhouettes (architecture, bridges, ridges, harbors, industry). Never repeat identical compositions back-to-back.
3. **Post-Text Optical Film Order**:
   - Always burn all typography overlays **before** applying the global 35mm film tone curve, fixed-lens vignette, and organic film grain so typography embeds naturally inside the emulsion.

---

## Workflow Execution

### Phase 0 · Theme Intake & Flexible Configuration (Ask Before Generating)

First run lightweight research on `<THEME / SUBJECT>` to map its authentic silhouettes, textures, signature objects, spaces, and cultural/technical highlights.

| Theme Archetype | Macro Subjects | Grand Horizon Subjects | Recommended Mode |
|---|---|---|---|
| **City & Cultural Tourism** | Local food bowls, ceramics, tea, carvings, lanterns | Bridges, temples, coastlines, mountains, modern skyline | **Mode B (`documentary`)** |
| **Brand & Product Launch** | Hardware chamfers, fabric weave, lenses, glass/metal rim | Studio domes, architecture, test tracks, earth limb | **Mode A (`minimalist`)** |
| **Craft & Gastronomy** | Dough, kiln fire, potter's hands, simmering broth | Workshops, terraced farms, coastal salt pans | **Mode B (`documentary`)** |
| **Nature, Science & Art** | Cells, minerals, leaves, chalk arc, ink paper | Glaciers, ocean swells, observatories, planetary limb | **Mode A or Mode B** |

Confirm 5 choices with the user:
1. **Aesthetic Mode**: `minimalist` (Mode A — Opus 5.5 Classic) vs `documentary` (Mode B — Cinematic Documentary).
2. **Theme & Title Style**: Target theme, title copy (plus optional `caption` in Mode A, or centered `title_cn` + optional `title_pos` face-avoidance in Mode B), and whether real photographs will be integrated.
3. **Duration & Shot Count** (see [references/pacing-and-music.md](./references/pacing-and-music.md)): `15s` (22 shots), `24s` (36 shots, default), `36s` (52 shots), or custom reference video.
4. **Music Route**: `Option A` bundled `resources/default_bgm.m4a` (`24.0s`), `Option B` agent-arranged/generated track, or `Option C` user-provided audio/video.
5. **Visual & Motion Providers**: Any image/video generator (or real photos). For external cloud/browser tools, use strict **sequential single-profile batching** with randomized cooldowns (`--jitter`) and reuse one project ID to respect rate limits.

Initialize `<PROJECT_DIR>` and extract/generate cuts first:
```bash
python scripts/extract_cuts.py --project <PROJECT_DIR> --preset 24s
# Or from custom reference video / audio:
# python scripts/extract_cuts.py --project <PROJECT_DIR> --from-video <ref.mp4>
```

---

### Phase 1 · Domain & Visual Fact-Check + N-Shot Storyboard

Read [references/storyboard-schema.md](./references/storyboard-schema.md) and [references/aesthetic-and-prompts.md](./references/aesthetic-and-prompts.md).
- **Mandatory Fact-Check**: Verify authentic visual colors, materials, silhouettes, and nomenclature before writing prompts (e.g., broth clarity/color, noodle thickness, roof eaves geometry, exact landmark towers, or product chamfers).
- Write `<PROJECT_DIR>/storyboard/storyboard.json` following `resources/storyboard_template.json` (Mode A) or `resources/storyboard_documentary_template.json` (Mode B), matching `<PROJECT_DIR>/reference/cuts.json` 1:1.

---

### Phase 2 · Still Generation & Pixel-Level Dome Alignment

1. Generate all `N` raw 16:9 stills into `<PROJECT_DIR>/assets/stills_raw/shot_01.png` .. `shot_NN.png` (or `.jpg`/`.webp`).
   - For **vertical or flat real photos**, place them centered on a `1536×864` blurred-flank outpaint guide canvas before running high-fidelity image editing.
2. Run alignment and build the red-arc QC contact sheet:
   ```bash
   # Mode A:
   python scripts/align_dome.py --project <PROJECT_DIR> --style minimalist
   # Mode B (gentle zoom-crop, zero edge streaks):
   python scripts/align_dome.py --project <PROJECT_DIR> --style documentary
   ```
3. **Mandatory Visual Inspection**: Open `<PROJECT_DIR>/review/stills_contact.jpg` and verify framing, polarity/title-zone luminance, and zero border streaks. Tweak individual shots via `<PROJECT_DIR>/review/dy_overrides.json` (or `keep_unshifted: true` in Mode B) and re-run `align_dome.py`.

---

### Phase 3 · 4× Optical Typography & 0-Cost Animatic Gate

1. Render 4× supersampled overlays:
   ```bash
   python scripts/render_overlays.py --project <PROJECT_DIR> --style <minimalist|documentary>
   ```
   Confirm all contrast checks pass (`delta >= 70` minimalist / `>= 65` documentary) and inspect human-subject shots so `title_pos` avoids faces/crowns.
2. Assemble the **0-video-credit preview** (`exports/preview_static.mp4`):
   ```bash
   python scripts/assemble_film.py --project <PROJECT_DIR> --mode static --style <minimalist|documentary> --verify
   ```
3. **User Gate**: Present `stills_contact.jpg` and `exports/preview_static.mp4` for rhythm, framing, and copy approval before spending video-generation credits.

---

### Phase 4 · Selective Fixed-Camera Motion & Anchor Audit

1. **Pure Optical Light Sweep (0 Credits — Ideal for Darkroom Hero Stills)**:
   ```bash
   python scripts/light_sweep_motion.py \
     --input <PROJECT_DIR>/assets/stills_aligned/shot_01.png \
     --output <PROJECT_DIR>/assets/clips_motion/shot_01.mp4 \
     --frames <N_FRAMES_SHOT_01> \
     --strip <PROJECT_DIR>/review/shot01_sweep_progression.jpg
   ```
2. **External I2V on Selected Long / High-Dynamic Hero Shots**:
   - Compress aligned stills to `<= 1.5MB` JPEGs in `assets/i2v_inputs/` before upload.
   - Enforce locked-tripod prompts (`zero pan/tilt/zoom; foreground arc stationary; only subtle steam/smoke/water/clouds/blink/bird motion`).
   - Run sequential calls with cooldowns; **never auto-retry** an uncertain/ambiguous billing error.
   - Save clips to `<PROJECT_DIR>/assets/clips_motion/shot_XX.mp4`.
3. **Mandatory Anchor & Stability Audit**:
   ```bash
   python scripts/audit_clips.py --project <PROJECT_DIR>
   ```
   Visually inspect `<PROJECT_DIR>/review/motion_qa_strip.jpg`. Quarantine any clip with `anchorMAE > 35`, background hallucination, or horizon drift to `review/rejected_motion/` so assembly falls back cleanly to its aligned still (or breathing push in Mode B).

---

### Phase 5 · Final Hybrid Assembly & Verification

Assemble the final 1080p · 24fps film with post-text 35mm optical finish:
```bash
python scripts/assemble_film.py --project <PROJECT_DIR> --mode final --style <minimalist|documentary> --verify
```
Verify:
- `1920×1080`, `24/1 fps`, exact frame sum matching `cuts.json`, full stereo audio;
- **0-frame drift across all `N - 1` cuts**;
- Visually inspect extracted review frames from `exports/film_final.mp4`.

---

### Phase 6 · Dual-Ratio Cinema Poster Covers

Render 4× supersampled 16:9 (`1920×1080`) and 3:4 (`1056×1408`) theatrical covers:
```bash
python scripts/build_covers.py \
  --project <PROJECT_DIR> \
  --base-16x9 <path_to_16x9_base> \
  --base-3x4 <path_to_3x4_base> \
  --title-en "<TITLE_EN>" \
  --title-cn "<TITLE_CN_SPACED>" \
  --tagline "<SHORT_TAGLINE>" \
  --slogan "THERE'S MORE TO DISCOVER"
```
Verify upper-sky text contrast on both covers (`--dark-text` for pale dawn skies, default warm ivory for deep twilight/night skies) before final delivery.

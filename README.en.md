[简体中文](./README.md) | English

# Horizon-Arc Film (`horizon-arc-film-opus5.5`)

> A **pure Python + FFmpeg, zero-frontend-dependency, model- and platform-agnostic** dual-mode Agent Skill for crafting minimalist, 35mm cinema-grade short films across **any visual theme**.  
> Inspired by the **Claude Opus 5.5 launch film** visual grammar, upgraded in **v2.0** with both **Mode A (Minimalist Polarity)** and **Mode B (Cinematic Documentary)**.

![Horizon-Arc Film Showcase](./examples/hero_showcase.jpg)

---

## v2.0 Dual Aesthetic Modes

| Dimension | Mode A · `minimalist` (Opus 5.5 Classic) | Mode B · `documentary` *(Recommended for Cities, Culture & Food)* |
|---|---|---|
| **Upper 50% Space** | Pure uncluttered void or pale mist (`DARK` vs `BRIGHT` contrast) | **Real-world environmental depth** (wood table steam bokeh, temple incense, coastal tides, dusk streets) |
| **Color Progression** | Strict odd=`DARK` ↔ even=`BRIGHT` alternating polarity | **Smooth chapter color flow** (warm amber → coastal blue → emerald → granite gold → crimson climax → dusk finale) |
| **Living Subjects** | Pure horizon silhouettes | **Human & living breakthroughs allowed** above the arc (artisans, smiling eyes, martial monks, birds) |
| **Typography** | Curved Georgia slogan (`There's → more to → discover`) + optional bottom Songti | **Single centered Songti axis (`y ≈ 22.5%`)** with auto dark/ivory contrast & Gaussian halo (no English slogan, no black bar) |
| **Alignment & Motion** | Full `R=2200px` lock; selective I2V + 0-credit optical light sweep | Gentle zoom-crop alignment (`dy <= 44px`, zero edge streaks) + high-ratio I2V + **`1.00→1.02` breathing micro-push** |

---

## Visual Grammar & Rendered Examples

### 1. Mode B · Cinematic Documentary Mode (Environmental Depth × Living Subjects × Soft-Halo Songti)

With `--style documentary`, the upper half carries authentic atmospheric depth while single-axis Songti titles automatically invert polarity (`#1E1B18` vs `#F5F1E8` + soft Gaussian dark halo) and dodge human silhouettes via `title_pos`:

![Cinematic Documentary Mode Showcase](./examples/documentary_mode_showcase.jpg)

### 2. Mode A · Locked Convex Horizon Arc & 100% Odd/Even Luminance Polarity

Every pre-finale frame aligns its physical horizon silhouette to one identical shallow convex circular dome (`(960, 2746)`, `R = 2200px` @ 1080p, apex at `x = 50%`, `y = 50.5%`), strictly alternating **`DARK` (odd) ↔ `BRIGHT` (even)** skies and weaving macro textures with grand horizons:

![16-Shot Arc Alignment & Polarity Grid](./examples/arc_alignment_grid.jpg)

### 3. Arc-Curved Serif Progression × Feathered Captions × Post-Text 35mm Grain

In Mode A, 4× supersampled serif typography (`R_text = 2228px`) scales progressively along the horizon curve (default `There's` → `more to` → `discover`, customizable), automatically inverting between **soft ink black (`#1B1917`)** and **warm ivory (`#F4EFE6`)** — and **all text is composited before the 35mm tone curve, fixed-lens vignette, and organic grain**:

![Typography & 35mm Optical Grain Triptych](./examples/typography_grain_demo.jpg)

### 4. 0-Credit Geometric-Masked Optical Light Sweep

On minimalist darkroom object openers, AI video generators often hallucinate studio shelves or corrupt the rim contour. `scripts/light_sweep_motion.py` animates a directional warm spotlight across the curved silhouette in linear light using a strict `y >= y_arc(x) + 2` geometric mask—guaranteeing zero silhouette drift and zero halo lift in the black void:

![Optical Light Sweep Progression](./examples/light_sweep_demo.jpg)

### 5. Dual-Ratio Cinema Poster Covers (16:9 + 3:4)

`scripts/build_covers.py` delivers matched **16:9 widescreen (1920×1080)** and **3:4 vertical (1056×1408)** theatrical poster covers with 4× supersampled typography and unified film finish, ready for YouTube, Bilibili, TikTok/Douyin, and Xiaohongshu:

![Dual-Ratio Cinema Covers Showcase](./examples/covers_showcase.jpg)

---

## Supported Theme Archetypes

| Theme Archetype | Macro Subjects | Grand Horizon Subjects | Recommended Mode |
|---|---|---|---|
| **City & Cultural Tourism** | Local dishes, ceramics, tea steam, carvings, lanterns | Bridges, temples, coastlines, mountains, twilight skyline | **Mode B (`documentary`)** |
| **Brand & Product Launch** | Chamfered metal, woven fabric, optical glass, watch bezel | Studio domes, brutalist facades, test tracks, planetary limb | **Mode A (`minimalist`)** |
| **Craft & Gastronomy** | Kneaded dough, kiln fire, potter's hands, simmering broth | Workshops, terraced fields, salt flats, timber arcades | **Mode B (`documentary`)** |
| **Nature, Science & Art** | Leaf veins, mineral fractures, petri plates, chalk arc | Glacial ridges, ocean swells, observatories, atmospheric limb | **Mode A or Mode B** |

---

## Duration Presets & 3-Way Music Routing

| Preset | Duration | Shots | Frames (24fps) | Ideal Use Case |
|---|---|---|---|---|
| `15s` (Compact) | `~15.0s` | `22` | `360f` | Product teasers, single-craft spotlights, towns, short social hooks |
| **`24s` (Classic Opus 5.5)** | `24.04s` | `36` | `577f` | **Default recommendation** — 1:1 lock with bundled `resources/default_bgm.m4a` |
| `36s` (Extended) | `~36.0s` | `52` | `864f` | Mega-cities, multi-chapter brand retrospectives, provincial showcases |
| Custom Video | Variable | Auto | Frame-locked | `--from-video` extracts lossless audio & cut boundaries automatically |

**Three-Way Music Options**:
1. **Bundled Default Score** (`resources/default_bgm.m4a`, clean metadata-stripped 24s AAC stereo);
2. **Agent-Composed / Generated Score** matched to `15s` / `36s` cue timestamps and instrumentation preferences;
3. **User-Supplied Audio or Reference Video** for beat-locked or frame-exact replication.

---

## 6-Phase Production Pipeline

1. **Phase 0 · Theme Intake & Mode Selection**: Choose **Mode A (`minimalist`)** vs. **Mode B (`documentary`)**, duration preset, music route, and visual/motion providers.
2. **Phase 1 · Domain Fact-Check & Storyboard**: Verify authentic dish colors, landmarks, and material details; generate an anti-AI 35mm `storyboard.json`.
3. **Phase 2 · Still Generation & Alignment**: Generate stills sequentially with cooldowns (or outpaint `3:4` real photos via a `1536×864` blurred-flank guide canvas), align via `align_dome.py --style <minimalist|documentary>`, and inspect the red-arc contact sheet.
4. **Phase 3 · 4× Typography & 0-Credit Preview Gate**: Render overlays with `render_overlays.py --style ...` and export `preview_static.mp4` for rhythm approval before spending video credits.
5. **Phase 4 · Selective Motion & Anchor Audit**: Animate darkroom objects with `light_sweep_motion.py`, run locked-tripod I2V selectively, and enforce `audit_clips.py` (bad clips cleanly fall back to stills or breathing micro-push in Mode B).
6. **Phase 5 & 6 · Final Assembly & Dual Covers**: Run `assemble_film.py --mode final --style ... --verify` (**0-frame cut-drift verification**) and generate `16:9` + `3:4` cinema covers via `build_covers.py`.

---

## Prerequisites & Quickstart

### Requirements
- **FFmpeg & FFprobe** on `PATH`
- **Python 3.10+** with:
  ```bash
  pip install pillow numpy opencv-python
  ```
- **System Fonts** (auto-detected across Windows/macOS/Linux, or pass `--en-font` / `--cn-font`):
  - English serif: `Georgia` (fallback: `Times New Roman`, `DejaVu Serif`)
  - CJK Songti: `Noto Serif SC` / `Source Han Serif SC` / `STSong` / `SimSun`

### Install & Run

Install via the `skills` CLI or clone directly into your project `.agents/skills/` or global `~/.agents/skills/` directory:

```bash
npx skills add Wexexortexort/horizon-arc-film-opus5.5
# or clone directly:
git clone https://github.com/Wexexortexort/horizon-arc-film-opus5.5.git ~/.agents/skills/horizon-arc-film-opus5.5
```

Then instruct your AI agent:

> "Use `horizon-arc-film-opus5.5` in **Mode B (`documentary`)** to produce a 24-second film for `<Your Theme / City / Brand>`."

Or run individual stages directly from the CLI (pass `--style documentary` for Mode B, or omit for Mode A):

```bash
# 1. Initialize workspace & 24s/36-shot cut timeline
python scripts/extract_cuts.py --project ./my_film --preset 24s

# 2. Align stills (zero-streak zoom-crop in documentary mode) & build QA grid
python scripts/align_dome.py --project ./my_film --style documentary

# 3. Render 4x supersampled single-axis Songti overlays
python scripts/render_overlays.py --project ./my_film --style documentary

# 4. Build 0-credit preview with breathing micro-push
python scripts/assemble_film.py --project ./my_film --mode static --style documentary --verify

# 5. Optional: 0-credit optical spotlight sweep for darkroom hero objects
python scripts/light_sweep_motion.py --input ./my_film/assets/stills_aligned/shot_01.png --output ./my_film/assets/clips_motion/shot_01.mp4 --frames 55

# 6. Audit I2V clips, assemble final 1080p 24fps film (post-text 35mm grain), and verify 0-frame drift
python scripts/audit_clips.py --project ./my_film
python scripts/assemble_film.py --project ./my_film --mode final --style documentary --verify

# 7. Render 16:9 landscape & 3:4 vertical cinema covers
python scripts/build_covers.py --project ./my_film --base-16x9 <16x9_art> --base-3x4 <3x4_art> --title-en "Horizon" --title-cn "万 象 弧 线"
```

---

## Directory Structure

```text
horizon-arc-film-opus5.5/
├── SKILL.md                               # Core agent workflow & dual-mode gates
├── README.md                              # Simplified Chinese documentation (default)
├── README.en.md                           # English documentation
├── LICENSE                                # MIT License
├── examples/                              # Desensitized visual showcase assets
│   ├── hero_showcase.jpg                  # 2×4 alternating polarity & multi-scale overview
│   ├── documentary_mode_showcase.jpg      # Mode B environmental depth + living subjects + Songti
│   ├── arc_alignment_grid.jpg             # Mode A 16-shot R=2200px crimson-arc & luma QA grid
│   ├── typography_grain_demo.jpg          # Mode A curved serif + feathered caption + 35mm grain
│   ├── light_sweep_demo.jpg               # 0-credit geometric-masked spotlight progression
│   └── covers_showcase.jpg                # 16:9 landscape + 3:4 vertical cinema covers
├── references/
│   ├── aesthetic-and-prompts.md           # Dual-mode grammar, dome geometry & anti-AI 35mm rules
│   ├── pacing-and-music.md                # 4-tier tempo scaling & 3-way music routing
│   └── storyboard-schema.md               # N-shot JSON schema & domain fact-check guide
├── resources/
│   ├── default_bgm.m4a                    # Clean metadata-stripped 24s soundtrack
│   ├── default_cuts_36.json               # Classic 36-shot / 577-frame timeline
│   ├── storyboard_template.json           # Mode A storyboard JSON template
│   └── storyboard_documentary_template.json # Mode B cinematic documentary storyboard template
└── scripts/
    ├── extract_cuts.py                    # Preset generator or video cut/audio extractor
    ├── align_dome.py                      # Dual-mode R=2200px dome alignment & QA grid
    ├── render_overlays.py                 # Dual-mode 4× supersampled typography renderer
    ├── light_sweep_motion.py              # 0-credit geometric-masked museum spotlight sweep
    ├── audit_clips.py                     # First-frame anchor & dome stability QA for any I2V tool
    ├── assemble_film.py                   # Dual-mode static/breathing/final assembly + verifier
    └── build_covers.py                    # 16:9 landscape & 3:4 vertical cinema poster covers
```

---

## Inspiration & Credits

The curved-horizon geometry and four-tier accelerating rhythm are inspired by the **Anthropic Claude Opus 5.5 launch film** and the community wave of curved-horizon montages it sparked. **v2.0 Mode B (Cinematic Documentary)** further incorporates documentary storytelling practices—real-world environmental depth, chapter color flow, living subject breakthroughs, and minimal single-axis Songti titles—into one portable Python + FFmpeg harness.

[简体中文](./README.md) | English

# Horizon-Arc Film (`horizon-arc-film-opus5.5`)

> A **pure Python + FFmpeg, zero-frontend-dependency, model- and platform-agnostic** Agent Skill for crafting minimalist, 35mm cinema-grade short films across **any visual theme**.  
> Inspired by the **Claude Opus 5.5 launch film** visual grammar: a single locked centered convex horizon curve connecting diverse worlds across scales in every hard cut.

![Horizon-Arc Film Showcase](./examples/hero_showcase.jpg)

---

## Why This Skill?

Rather than outputting generic slideshows or locking you into Node/Remotion or a single video SaaS vendor, this package turns **strict visual discipline and pixel-level verification** into a portable local pipeline:

- **Universal Theme Support**: Built for **cities & cultural tourism** (complete with optional location captions and dual social covers) as well as **brand/product launches, artisanal crafts, gastronomy, architecture, science/nature essays, and conceptual art reels**.
- **Zero Vendor or Frontend Lock-In**: Pure `Python 3.10+` (Pillow / NumPy / OpenCV) + `FFmpeg`. Works seamlessly with any image/video generator, local diffusion model, or authentic photography.
- **Flexible Pacing Presets**: Choose **`15s` (22 shots)**, **`24s` (36 shots — Classic Opus 5.5 rhythm)**, **`36s` (52 shots)**, or extract exact frame cuts from any reference `.mp4`.
- **3-Way Music Routing**: Ships with a clean metadata-free 24s default score (`resources/default_bgm.m4a`), or routes cleanly to an agent-composed soundtrack or user-supplied audio/video.
- **Hybrid Motion & 0-Credit Optical Light Sweep**: Validates rhythm first with a 0-video-credit static animatic; provides a geometric-masked linear-light **0-credit museum spotlight animator** (`light_sweep_motion.py`) for darkroom objects (eliminating AI background hallucinations), and enforces strict first-frame anchor QA (`audit_clips.py`) on any external I2V clips.

---

## Visual Grammar & Rendered Examples

### 1. Locked Convex Horizon Arc & 100% Odd/Even Luminance Polarity

Every pre-finale frame aligns its physical horizon silhouette to one identical shallow convex circular dome (`(960, 2746)`, `R = 2200px` @ 1080p, apex at `x = 50%`, `y = 50.5%`), preserving clean upper negative space while strictly alternating **`DARK` (odd) ↔ `BRIGHT` (even)** skies and weaving macro textures with grand horizons:

![16-Shot Arc Alignment & Polarity Grid](./examples/arc_alignment_grid.jpg)

### 2. Arc-Curved Serif Progression × Feathered Captions × Post-Text 35mm Grain

During the mid-to-climax crescendo, 4× supersampled serif typography (`R_text = 2228px`) scales progressively along the horizon curve (default `There's` → `more to` → `discover`, customizable), automatically inverting between **soft ink black (`#1B1917`)** and **warm ivory (`#F4EFE6`)**. Optional bottom captions sit over a frameless feathered edge gradient—and **all text is composited before the 35mm tone curve, fixed-lens vignette, and organic grain**, embedding typography directly into the film emulsion:

![Typography & 35mm Optical Grain Triptych](./examples/typography_grain_demo.jpg)

### 3. 0-Credit Geometric-Masked Optical Light Sweep

On minimalist darkroom object openers, AI video generators often hallucinate studio shelves or corrupt the rim contour. `scripts/light_sweep_motion.py` animates a directional warm spotlight across the curved silhouette in linear light using a strict `y >= y_arc(x) + 2` geometric mask—guaranteeing zero silhouette drift and zero halo lift in the black void:

![Optical Light Sweep Progression](./examples/light_sweep_demo.jpg)

### 4. Dual-Ratio Cinema Poster Covers (16:9 + 3:4)

`scripts/build_covers.py` delivers matched **16:9 widescreen (1920×1080)** and **3:4 vertical (1056×1408)** theatrical poster covers with 4× supersampled typography and unified film finish, ready for YouTube, Bilibili, TikTok/Douyin, and Xiaohongshu:

![Dual-Ratio Cinema Covers Showcase](./examples/covers_showcase.jpg)

---

## Supported Theme Archetypes

| Theme Archetype | Macro Subjects | Grand Horizon Subjects | Bottom Caption Style |
|---|---|---|---|
| **City & Cultural Tourism** | Craft vessels, regional cuisine, tea steam, carvings | Mountain ridges, stone bridges, historic eaves, civic venues | Recommended (`Place · Motif`) |
| **Brand & Product Launch** | Chamfered metal, woven fabric, optical glass, watch bezel | Studio domes, brutalist facades, test tracks, planetary limb | Optional (process cues or `""` pure minimalist) |
| **Craft & Gastronomy** | Kneaded dough, kiln fire, potter's hands, simmering broth | Workshops, terraced fields, salt flats, timber arcades | Recommended (`Material · Craft`) |
| **Nature, Science & Art** | Leaf veins, mineral fractures, petri plates, chalk arc | Glacial ridges, ocean swells, observatories, atmospheric limb | Optional (poetic cue or `""`) |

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

1. **Phase 0 · Theme Intake & Configuration**: Research authentic subjects and confirm caption preference, duration preset, music route, and visual/motion providers.
2. **Phase 1 · Domain Fact-Check & Storyboard**: Verify real colors, architectural crowns, and material details; generate an anti-AI 35mm `storyboard.json`.
3. **Phase 2 · Still Generation & Dome Alignment**: Generate stills (or outpaint `3:4` real photos via a `1536×864` blurred-flank guide canvas), align to `R = 2200px` via `align_dome.py`, and inspect the red-arc contact sheet.
4. **Phase 3 · 4× Typography & 0-Credit Static Gate**: Render overlays with `render_overlays.py` (verifying contrast `delta >= 70`) and export `preview_static.mp4` for pacing approval before spending video credits.
5. **Phase 4 · Selective Motion & Anchor Audit**: Animate darkroom hero shots with `light_sweep_motion.py`, run locked-tripod I2V selectively on dynamic shots, and enforce `audit_clips.py` (`anchorMAE` + red-arc check; bad clips automatically fall back to aligned stills).
6. **Phase 5 & 6 · Final Assembly & Dual Covers**: Run `assemble_film.py --mode final --verify` (**0-frame cut-drift verification**) and generate `16:9` + `3:4` cinema covers via `build_covers.py`.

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

> "Use `horizon-arc-film-opus5.5` to produce a 24-second promotional film for `<Your Theme / City / Brand>`."

Or run individual stages directly from the CLI:

```bash
# 1. Initialize workspace & 24s/36-shot cut timeline
python scripts/extract_cuts.py --project ./my_film --preset 24s

# 2. Align stills to the R=2200px dome & generate red-arc QA grid
python scripts/align_dome.py --project ./my_film

# 3. Render 4x supersampled curved serif & optional bottom captions
python scripts/render_overlays.py --project ./my_film

# 4. Build 0-credit static animatic for rhythm approval
python scripts/assemble_film.py --project ./my_film --mode static --verify

# 5. Optional: 0-credit optical spotlight sweep for Shot #01 darkroom hero
python scripts/light_sweep_motion.py --input ./my_film/assets/stills_aligned/shot_01.png --output ./my_film/assets/clips_motion/shot_01.mp4 --frames 55

# 6. Audit I2V clips, assemble final 1080p 24fps film (post-text 35mm grain), and verify 0-frame drift
python scripts/audit_clips.py --project ./my_film
python scripts/assemble_film.py --project ./my_film --mode final --verify

# 7. Render 16:9 landscape & 3:4 vertical cinema covers
python scripts/build_covers.py --project ./my_film --base-16x9 <16x9_art> --base-3x4 <3x4_art> --title-en "Horizon" --title-cn "万 象 弧 线"
```

---

## Directory Structure

```text
horizon-arc-film-opus5.5/
├── SKILL.md                          # Core agent workflow & quality gates
├── README.md                         # Simplified Chinese documentation (default)
├── README.en.md                      # English documentation
├── examples/                         # Desensitized visual showcase assets
│   ├── hero_showcase.jpg             # 2×4 alternating polarity & multi-scale overview
│   ├── arc_alignment_grid.jpg        # 16-shot R=2200px crimson-arc & luma QA grid
│   ├── typography_grain_demo.jpg     # Curved serif + feathered caption + 35mm grain triptych
│   ├── light_sweep_demo.jpg          # 0-credit geometric-masked spotlight progression
│   └── covers_showcase.jpg           # 16:9 landscape + 3:4 vertical cinema covers
├── references/
│   ├── aesthetic-and-prompts.md      # Dome geometry, anti-AI 35mm rules & photo outpainting
│   ├── pacing-and-music.md           # 4-tier tempo scaling & 3-way music routing
│   └── storyboard-schema.md          # N-shot JSON schema & domain fact-check guide
├── resources/
│   ├── default_bgm.m4a               # Clean metadata-stripped 24s soundtrack
│   ├── default_cuts_36.json          # Classic 36-shot / 577-frame timeline
│   └── storyboard_template.json      # Universal theme storyboard JSON template
└── scripts/
    ├── extract_cuts.py               # Preset generator or video cut/audio extractor
    ├── align_dome.py                 # Pixel-level R=2200px dome alignment & red-arc contact sheet
    ├── render_overlays.py            # 4× supersampled curved serif & optional bottom captions
    ├── light_sweep_motion.py         # 0-credit geometric-masked museum spotlight sweep
    ├── audit_clips.py                # First-frame anchor & dome stability QA for any I2V tool
    ├── assemble_film.py              # Frame-exact static/final assembly + 0-drift cut verifier
    └── build_covers.py               # 16:9 landscape & 3:4 vertical cinema poster covers
```

---

## Inspiration & Credits

The visual grammar and four-tier accelerating rhythm are inspired by the **Anthropic Claude Opus 5.5 launch film** and the community wave of curved-horizon match-cut montages it sparked. This package distills that aesthetic into a standalone Python + FFmpeg production harness with parametric pacing presets, hybrid motion QA, and dual-ratio poster delivery for any creative theme.

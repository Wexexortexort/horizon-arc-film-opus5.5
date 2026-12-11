---
name: horizon-arc-film-opus5.5
description: >-
  Create cinematic, minimalist horizon-arc montage short films (16:9, 24fps) for any
  theme — cities & cultural tourism, brand & product launches, craft & intangible heritage,
  gastronomy, architecture, nature, or conceptual art — inspired by the Claude Opus 5.5
  launch film visual grammar: a locked centered convex horizon arc across every cut,
  strict dark/bright alternating contrast, multi-tier tempo acceleration, arc-curved
  serif English typography, optional frameless Songti captions, 35mm post-text optical
  grain, and 16:9 + 3:4 cinema poster covers.
---

# Horizon-Arc Film (Opus 5.5 Aesthetic)

A provider-agnostic, pure Python + FFmpeg production workflow for directing and assembling minimalist, 35mm cinema-grade short films inspired by the **Claude Opus 5.5 launch film** visual language — designed for **any visual theme** (with city & regional promos as a flagship preset).

It locks down the **aesthetic grammar, shot choreography, pixel-level arc geometry, typography, and optical film pipeline**, while leaving **theme scope, duration/shot count, music sourcing, and image/video generation providers** cleanly decoupled for any environment.

---

## Core Non-Negotiable Aesthetic Rules

1. **Locked Centered Convex Horizon Arc (`R = 2200px` @ 1080p)**:
   - Every shot before the closing frame places its physical silhouette top edge along one identical symmetrical shallow convex circular dome: **apex at `x = 50%` (`960px`), `y = 50.5%` (`546px`)**, curving smoothly downward to `~71%` (`768px`) at the left and right edges.
   - The upper 50% must remain clean negative space (zero clutter, zero embedded AI text, zero watermarks).
   - The final closing shot extends that exact curve into a slender water-mirror bund / reflective horizon under a calm dawn sky, with clean upper-sky space for the closing title.
2. **100% Dark / Bright Alternating Polarity**:
   - **Odd shots (`DARK`)**: Deep low-key upper sky (`top_luma <= 85`), paired with warm ivory center text (`#F4EFE6`).
   - **Even shots (`BRIGHT`)**: Luminous high-key upper sky (`top_luma >= 150`), paired with soft ink-black center text (`#1B1917`).
   - Never place two consecutive shots with the same sky brightness polarity.
3. **Scale & Subject Interweaving (Zero Repetition)**:
   - Alternate macro details (materials, craft hands, utensils, botanical/micro textures) with grand silhouettes (landmarks, industrial forms, mountains, architecture, cosmic horizons). Never repeat the same visual silhouette in adjacent cuts.
4. **Post-Text Optical Film Order**:
   - Always burn all typography overlays **before** applying the global 35mm film tone curve, fixed-lens vignette, and organic film grain so the type sits inside the emulsion rather than floating on top.

---

## Workflow Execution

### Phase 0 · Theme Intake & Flexible Configuration (Ask Before Generating)

First run lightweight research on `<THEME / SUBJECT>` to map its real visual silhouettes, textures, signature objects, spaces, and cultural/technical highlights.

| Theme Archetype | Macro Subjects | Grand Horizon Subjects | Bottom Caption Style |
|---|---|---|---|
| **City & Cultural Tourism** | Craft vessels, local cuisine, tea/herbs, carvings | Mountains, bridges, historic gables, modern venues | Recommended (`地标 · 意象`) |
| **Brand & Product Launch** | Hardware chamfers, fabric weave, lenses, ceramic/metal rim | Architecture, studio dome, earth limb, test track | Optional (short phrases or `""` pure minimalist) |
| **Craft & Gastronomy** | Dough, broth, blade, kiln fire, potter's hands | Workshops, terraced farms, coastal salt pans, markets | Recommended (`器物 · 工序`) |
| **Nature, Science & Art** | Cells, minerals, leaves, chalk arc, ink paper | Glaciers, ocean swells, observatories, planetary limb | Optional (`意象短语` or `""`) |

Present tailored recommendations and confirm 4 choices with the user:

1. **Theme & Subtitle Style**: Confirm target theme, whether to include bottom frameless Songti captions (`caption`, optional — leave empty `""` for ultra-minimalist films), and whether real local photos will be integrated.
2. **Duration & Shot Count** (see [references/pacing-and-music.md](./references/pacing-and-music.md)):
   - **Compact (`~15s` · `22` shots)**: Ideal for focused product teasers, single crafts, or towns.
   - **Classic Opus 5.5 Rhythm (`24s` · `36` shots)** *(Default recommendation)*: Matches the bundled `resources/default_bgm.m4a` 1:1.
   - **Extended Showcase (`36s` · `52` shots)**: Dual breathing peaks for mega-cities, brand flagships, or multi-chapter retrospectives.
   - **Custom Reference Video**: Extract frame-exact cuts from any clip provided by the user.
3. **Music Route**:
   - **Option A — Bundled Default BGM**: Use `resources/default_bgm.m4a` (`24.0s`, AAC 44.1kHz stereo) + `resources/default_cuts_36.json`.
   - **Option B — Agent-Arranged / Newly Generated Music**: Compose or generate a new track matching the selected duration and four-tier acceleration curve, then extract beat-locked cuts.
   - **Option C — User-Provided Audio / Reference Video**: Extract audio and/or cut timeline with `scripts/extract_cuts.py`.
4. **Visual Generation & Motion Route (Provider-Agnostic)** & **Copy**:
   - Any image generator (host built-in, local diffusion, cloud API) and/or real photographs (outpainted onto a 16:9 curved horizon).
   - Any video generator (locked-tripod micro-motion only) OR 0-cost static + `scripts/light_sweep_motion.py` optical museum spotlight sweep for darkroom hero shots.
   - Progressive arc-curved English slogan (default: `There's` → `more to` → `discover`, customizable) and closing sky title (`<TITLE_EN>` + optional `<TITLE_CN>`).

Initialize a clean project workspace `<PROJECT_DIR>` with subdirectories: `reference/`, `audio/`, `storyboard/`, `assets/stills_raw/`, `assets/stills_aligned/`, `assets/clips_motion/`, `assets/overlays/`, `review/`, `exports/`.

Generate or extract the cut timeline first:
```bash
python scripts/extract_cuts.py --project <PROJECT_DIR> --preset 24s
# Or from custom reference video / audio:
# python scripts/extract_cuts.py --project <PROJECT_DIR> --from-video <ref.mp4>
# python scripts/extract_cuts.py --project <PROJECT_DIR> --preset 15s --audio <bgm.m4a>
```

---

### Phase 1 · Domain & Visual Fact-Check + N-Shot Storyboard

Read [references/storyboard-schema.md](./references/storyboard-schema.md) and [references/aesthetic-and-prompts.md](./references/aesthetic-and-prompts.md).
- **Mandatory Fact-Check**: Verify authentic visual colors, materials, silhouettes, and nomenclature of the subject before writing prompts (e.g., whether a regional dish has dark vs. clear broth, authentic architectural crowns, exact product bevel geometry, or real craft tool shapes).
- Write `<PROJECT_DIR>/storyboard/storyboard.json` and a human-readable Markdown table following `resources/storyboard_template.json`, ensuring:
  - Total shots and integer `frames` match `<PROJECT_DIR>/reference/cuts.json` 1:1;
  - Strict `DARK`/`BRIGHT` alternation;
  - Anti-AI 35mm documentary photography cues (`Kodak Vision3 500T/250D`, `Leica 50mm/90mm`, zero fantasy mist/HDR sheen/oversized fake moons).

---

### Phase 2 · Still Generation & Pixel-Level Dome Alignment

1. Generate all `N` raw 16:9 stills into `<PROJECT_DIR>/assets/stills_raw/shot_01.png` .. `shot_NN.png` using whichever image tool or real photographs the user selected.
   - For **vertical or flat real photos**, place them centered on a `1536×864` blurred-flank outpaint guide canvas before running reference-guided editing (`input_fidelity=high`) to extend flanks seamlessly and bend straight ledges into the `R=2200px` convex curve.
2. Run pixel alignment and build the red-arc QC contact sheet:
   ```bash
   python scripts/align_dome.py --project <PROJECT_DIR>
   ```
3. **Mandatory Visual Inspection**: Open `<PROJECT_DIR>/review/stills_contact.jpg` and verify every shot against the red `R=2200px` curve:
   - Fix slight vertical offsets via `<PROJECT_DIR>/review/dy_overrides.json` and re-run `align_dome.py`.
   - Re-roll any shot with concave silhouettes, wrong dark/bright sky polarity, or cluttered upper skies.

---

### Phase 3 · 4× Optical Typography & 0-Cost Static Animatic Gate

1. Render 4× supersampled (`7680×4320` → `1920×1080`) overlays:
   ```bash
   python scripts/render_overlays.py --project <PROJECT_DIR>
   ```
   Confirm all arc-text local contrast checks report `delta >= 70`.
2. Assemble the **0-video-credit static animatic preview** (`exports/preview_static.mp4`):
   ```bash
   python scripts/assemble_film.py --project <PROJECT_DIR> --mode static --verify
   ```
3. **User Gate**: Present `stills_contact.jpg` and `exports/preview_static.mp4` for rhythm, alignment, and copy approval before spending video-generation credits.

---

### Phase 4 · Selective Fixed-Camera Motion & Anchor Audit

1. **Pure Optical Light Sweep (0 Credits — Ideal for Darkroom Hero Stills)**:
   For minimalist darkroom object shots (e.g., porcelain/jade/bronze/metal rim), avoid AI hallucinating background clutter by running:
   ```bash
   python scripts/light_sweep_motion.py \
     --input <PROJECT_DIR>/assets/stills_aligned/shot_01.png \
     --output <PROJECT_DIR>/assets/clips_motion/shot_01.mp4 \
     --frames <N_FRAMES_SHOT_01> \
     --strip <PROJECT_DIR>/review/shot01_sweep_progression.jpg
   ```
2. **External I2V on Selected Long / High-Dynamic Hero Shots**:
   - Compress aligned stills to `<= 1.8MB` JPEGs in `assets/i2v_inputs/` before upload.
   - Enforce strictly locked-tripod prompts (`zero pan/tilt/zoom; dome horizon completely stationary; only subtle mist/water/steam/sparks/walking motion`).
   - Save clips to `<PROJECT_DIR>/assets/clips_motion/shot_XX.mp4`.
3. **Mandatory Anchor & Stability Audit**:
   ```bash
   python scripts/audit_clips.py --project <PROJECT_DIR>
   ```
   Visually inspect `<PROJECT_DIR>/review/motion_qa_strip.jpg`. Any clip with `anchorMAE > 35`, background hallucination, or dome drift off the red arc MUST be quarantined to `review/rejected_motion/` so the film cleanly falls back to its pixel-locked still.

---

### Phase 5 · Final Hybrid Assembly & Verification

Assemble the final 1080p · 24fps film with post-text film tone curve, fixed-lens vignette, and 35mm organic grain:
```bash
python scripts/assemble_film.py --project <PROJECT_DIR> --mode final --verify
```
Check that `--verify` reports:
- `1920×1080`, `24/1 fps`, exact sum of frames matching `cuts.json`, full stereo audio stream;
- **0-frame drift across all `N - 1` hard cuts**;
- Visually inspect extracted review frames from `exports/film_final.mp4` to confirm clean arc clearance, readable captions, and natural 35mm texture.

---

### Phase 6 · Dual-Ratio Cinema Poster Covers

Generate or select clean text-free 16:9 and 3:4 base artworks (or real landscape/vertical photos with uncluttered upper skies), then render supersampled editorial titles and unified 35mm grain:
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
Visually inspect `exports/cover_16x9_landscape.png` (`1920×1080`) and `exports/cover_3x4_vertical.png` (`1056×1408`) before final delivery.

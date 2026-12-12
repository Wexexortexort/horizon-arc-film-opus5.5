# Aesthetic Grammar, Dome Geometry & Anti-AI Prompt Guide

## 1. Mathematical Dome Horizon Specification (`1920×1080`)

All pre-outro shots share one continuous spatial anchor so hard cuts feel like rhythmic transformations of a single physical horizon across any subject:

- **Circle Equation**: `y(x) = 2746.0 - sqrt(2200.0^2 - (x - 960.0)^2)`
- **Apex**: `(x = 960px [50.0%], y = 546px [50.56%])`
- **Frame Edges (`x = 0` / `1920`)**: `y ≈ 767px [71.0%]`
- **Curved Text Baseline (Mode A)**: `R_text = 2228px` centered at `(960, 2748)`, placing text apex at `y = 520px` (`~26px` clearance above the `546px` dome).

---

## 2. Mode A (`minimalist`) vs. Mode B (`documentary`) Grammar

### Mode A · Opus 5.5 Classic Polarity
Strict studio/graphic minimalism using odd/even luminance inversion:

| Shot Parity | Label | Required `top_luma` (upper 38%) | Center Arc Word Color | Target Sky / Backdrop Mood |
|---|---|---|---|---|
| **Odd (`1, 3, 5...`)** | `DARK` | `<= 85` (ideal `5–75`) | Warm Ivory `#F4EFE6` | Midnight indigo, darkroom charcoal, twilight slate, nocturnal forest, obsidian showcase |
| **Even (`2, 4, 6...`)** | `BRIGHT` | `>= 150` (ideal `180–245`) | Soft Ink `#1B1917` | Pale morning mist, sunlit plaster, rice-paper backdrop, overcast daylight, pastel dawn |

### Mode B · Cinematic Documentary Grammar *(Recommended for Cities, Culture & Food)*
Upgrades from flat studio cutouts to rich atmospheric storytelling while keeping the shared lower-half convex curve:

1. **Real-World Upper-Half Depth**: Replace sterile flat voids with authentic atmospheric depth (weathered dark wooden tabletops with rising steam bokeh, swirling temple incense smoke through sunbeams, twilight city arcades, harbor water reflections, misty mountain valleys). Keep `y = 18%–28%` clean/readable for the centered title.
2. **Smooth Chapter Color Flow**: Instead of jarring `0 ↔ 248` strobe jumps on every cut, organize shots into cohesive color chapters (e.g., Warm Amber Food → Coastal Slate Blue → Mountain Emerald → Ancient Granite Gold → Modern Steel Twilight → Vermilion Cultural Climax → Dusk Finale).
3. **Human & Living Breakthroughs**: Let expressive subjects naturally emerge above the horizon curve — a fisherwoman's bamboo hat against coastal mist, a craftsperson's smiling eyes above a silk fan rim, a martial artist standing squarely on a granite dome, egrets crossing a misty bridge, or twin pagodas framing the evening sky.
4. **Zoom-Crop Zero-Streak Alignment**: Use `align_dome.py --style documentary` (`dy` clamped `[-44, +44]`, `fit_and_shift_zoom_crop`) so large shifts never create 1px border streaks or bottom mirror artifacts.
5. **Single-Axis Soft-Halo Songti + Breathing Micro-Push**: Drop templated English slogans and heavy bottom gradient bars. Center one clean Songti title at `y = 22.5%` (use `title_pos` to dodge faces/crowns), auto-invert `#1E1B18` vs `#F5F1E8` against local luma, add a subtle Gaussian dark halo under light text, and enable `1.00→1.02` micro-push (`assemble_film.py --style documentary`) on any non-I2V cuts.

---

## 3. Anti-AI 35mm Documentary Prompt Discipline

Overused generative buzzwords (`epic`, `ethereal`, `volumetric god rays`, `cinematic glowing mist`, `hyperrealistic 8K`) trigger plastic CGI gloss, fake oversized moons, and artificial fog halos.

### Mandatory Replacement Language
- **Camera & Stock**: `Unstaged 35mm documentary photograph shot on Kodak Vision3 500T` (for tungsten/dusk/indoor) or `Kodak Vision3 250D` (for daylight/mist), `Leica 50mm`, `85mm`, or `90mm` lens.
- **Lighting Honesty**: `Honest slightly underexposed shadows`, `restrained real-world ambient lighting`, `natural atmospheric distance`, `authentic weathered surface patina`, `true organic film grain`.
- **Explicit Negatives**: `zero CGI sheen, zero HDR oversaturation, zero fantasy glow, zero oversized moon, no text, no borders`.

### Prompt Skeletons (`#01 .. #(N-1)`)
- **Mode A**: `Unstaged 35mm documentary [macro / wide] photograph of [<THEME> subject]: upper 50% is a [strict DARK / BRIGHT uncluttered backdrop]. Across the lower half of the 16:9 frame, [specific foreground edge] forms a wide, symmetrical, shallow convex circular dome peaking dead-center at 50% horizontal and 50.5% vertical, sloping smoothly downward to 71% at left and right edges. Shot on Kodak Vision3 [500T/250D] 35mm film, honest film grain, zero CGI gloss, no text, no borders.`
- **Mode B**: `Unstaged 35mm documentary [close-up / wide] photograph of [<THEME> subject]: across the lower half of the 16:9 frame, [specific curved rim/ridge/hat/arch] forms a wide symmetrical convex dome arc peaking near 50.5% vertical. The upper 50% reveals [authentic environmental depth: dark wood table bokeh / temple incense smoke / coastal horizon / dusk sky] with clean readable negative space around upper-center. Shot on Kodak Vision3 [500T/250D] 35mm film, Leica [50mm/85mm/90mm] lens, natural grain, zero CGI sheen, no text, no borders.`

---

## 4. Integrating Real Photographs (`3:4`, `4:3`, or Flat `16:9`)

When the user supplies authentic photographs whose aspect ratio is vertical (`3:4`) or whose horizon is flat/diagonal:
1. Do **not** blindly crop `3:4` to `16:9` (it destroys foreground subjects and reflections).
2. Build a `1536×864` guide canvas: center the photo and fill left/right flanks with mirrored + heavily Gaussian-blurred (`sigma=35`) edge strips.
3. Pass that canvas to an image-to-image / outpainting editor with **high input fidelity** to extend flanks seamlessly and reshape the foreground edge into the `50.5%` convex arc while keeping upper-center readable.

---

## 5. Optical Light Sweep vs. AI Video Generation (`I2V`)

- **Use `scripts/light_sweep_motion.py` (0-credit linear-light directional sweep)** for minimalist darkroom macro shots (e.g., porcelain, jade, brushed aluminum, glass, bronze) where AI video generators frequently hallucinate studio shelves or clutter in a flat dark void.
- **Use External I2V (locked-tripod mode)** for fluid/particulate/living dynamics: rising soup/tea steam, drifting temple incense smoke, flowing water/surf, gliding distant birds, swaying bamboo shadows, forge sparks, or a gentle eye blink.
- **On rapid cuts (`0.21s–0.50s`)**: in Mode A skip video generation cleanly; in Mode B rely on `--breathing-push` (`1.00→1.02` 2×-oversampled micro-zoom) so rapid cuts maintain cinematic flow alongside I2V hero shots.

# Aesthetic Grammar, Dome Geometry & Anti-AI Prompt Guide

## 1. Mathematical Dome Horizon Specification (`1920×1080`)

All pre-outro shots share one continuous spatial anchor so hard cuts feel like rhythmic transformations of a single physical horizon across any subject (cities, products, crafts, nature, or abstract matter):

- **Circle Equation**: `y(x) = 2746.0 - sqrt(2200.0^2 - (x - 960.0)^2)`
- **Apex**: `(x = 960px [50.0%], y = 546px [50.56%])`
- **Frame Edges (`x = 0` / `1920`)**: `y ≈ 767px [71.0%]`
- **Upper 50% Negative Space**: Pure, uncluttered background (dark sky/void on odd shots; bright mist/plaster/daylight sky on even shots). Never place floating objects, logos, watermarks, or embedded gibberish text in the upper half.
- **Curved Text Baseline**: `R_text = 2228px` centered at `(960, 2748)`, placing the text baseline apex at `y = 520px` (`~26px` clean breathing clearance above the `546px` dome apex).

---

## 2. Strict Luminance Polarity Matrix

| Shot Parity | Label | Required `top_luma` (upper 38%) | Center Arc Word Color | Target Sky / Backdrop Mood |
|---|---|---|---|---|
| **Odd (`1, 3, 5...`)** | `DARK` | `<= 85` (ideal `5–75`) | Warm Ivory `#F4EFE6` | Midnight indigo, darkroom charcoal, twilight slate, nocturnal forest, obsidian showcase |
| **Even (`2, 4, 6...`)** | `BRIGHT` | `>= 150` (ideal `180–245`) | Soft Ink `#1B1917` | Pale morning mist, sunlit plaster, rice-paper backdrop, overcast daylight, pastel dawn |

---

## 3. Anti-AI 35mm Documentary Prompt Discipline

Overused generative buzzwords (`epic`, `ethereal`, `volumetric god rays`, `cinematic glowing mist`, `hyperrealistic 8K`) trigger plastic CGI gloss, fake oversized moons, and artificial fog halos.

### Mandatory Replacement Language
- **Camera & Stock**: `Unstaged 35mm documentary photograph shot on Kodak Vision3 500T` (for `DARK` / twilight / indoor) or `Kodak Vision3 250D` (for `BRIGHT` / daylight), `Leica 50mm` or `90mm telephoto lens`.
- **Lighting Honesty**: `Honest slightly underexposed shadows`, `restrained real-world ambient lighting`, `natural atmospheric distance`, `authentic weathered surface patina`, `true organic film grain`.
- **Explicit Negatives**: `zero CGI sheen, zero HDR oversaturation, zero fantasy glow, zero oversized moon, no concave valleys, no tiny floating spheres, no text, no borders`.

### Prompt Skeleton (`#01 .. #(N-1)`)
> `Unstaged 35mm documentary [macro / wide] photograph of [<THEME / SUBJECT> authentic subject]: upper 50% is a [strict DARK / BRIGHT uncluttered backdrop]. Across the lower half of the 16:9 frame, [specific physical structure forming the horizon] forms a wide, symmetrical, shallow convex circular dome curve peaking dead-center at 50% horizontal and 50.5% vertical, sloping smoothly downward to 71% at left and right edges (large gentle circular arc, never concave, never flat). [Authentic surface details & restrained natural light]. Shot on Kodak Vision3 [500T/250D] 35mm film, Leica [50mm/90mm] lens, honest film grain, zero CGI gloss, no text, no borders.`

---

## 4. Integrating Real Photographs (`3:4`, `4:3`, or Flat `16:9`)

When the user supplies authentic photographs whose aspect ratio is vertical (`3:4`) or whose horizon is flat/diagonal:
1. Do **not** blindly crop `3:4` to `16:9` (it destroys foreground subjects and reflections).
2. First build a `1536×864` guide canvas: center the photo vertically/horizontally and fill the left/right flanks with mirrored + heavily Gaussian-blurred (`sigma=35`) edge strips.
3. Pass that canvas to an image-to-image / outpainting editor with **high input fidelity**, instructing it to:
   - Preserve the real central subject, texture, and reflections verbatim;
   - Seamlessly extend the sky, backdrop, and ground plane to the left/right edges;
   - Reshape the foreground ledge/water-rim into the `50.5%` apex shallow convex arc while keeping the upper 50% at the required `DARK` or `BRIGHT` polarity.

---

## 5. Optical Light Sweep vs. AI Video Generation (`I2V`)

- **Use `scripts/light_sweep_motion.py` (0-credit linear-light directional sweep)** for minimalist darkroom macro shots (e.g., porcelain, jade, brushed aluminum, glass, bronze) where AI video generators frequently hallucinate studio shelves or clutter in the clean dark void. Because it computes a geometric `y >= y_arc(x) + 2` mask in linear light, the dome silhouette stays 100% locked and the black sky remains completely halo-free.
- **Use External I2V (locked-tripod mode)** for shots with real physical fluid/particulate motion: flowing waterfalls, rising soup/tea steam, drifting valley clouds, forge sparks, spinning wheels/platters, or a lone traveler walking along the closing water-mirror bund.
- **Skip video generation** on `0.21s–0.50s` rapid-cut shots (`5–12 frames`); pixel-locked aligned stills paired with 35mm temporal grain cut crisper and save credits.

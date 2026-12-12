# Storyboard Schema & Domain Verification Checklist

## 1. `reference/cuts.json` Schema

Ordered JSON array of `N` objects (must sum to exact target frames at 24fps):

```json
[
  {
    "shot": 1,
    "start_frame": 0,
    "end_frame": 54,
    "frames": 55,
    "start_sec": 0.0,
    "end_sec": 2.2917,
    "dur_sec": 2.2917,
    "mid_frame": 27
  }
]
```

## 2. `storyboard/storyboard.json` Schema

Ordered JSON array of `N` shot records matching `cuts.json` 1:1. Common fields plus mode-specific typography fields:

### Shared Fields
| Field | Type | Description |
|---|---|---|
| `shot` | `int` | 1-based shot index (`1 .. N`) |
| `frames` | `int` | Exact integer frame count from `cuts.json` |
| `dur_sec` | `float` | `frames / 24.0` |
| `scale` | `string` | Category label (e.g., `Macro Material`, `Heritage`, `Gastronomy`, `Engineering`, `Portrait`) |
| `motion_mode` | `"static" \| "optical_light_sweep" \| "i2v"` | Chosen animation mode for Phase 4 |
| `motion_seconds` | `int` | Requested I2V clip length (`0` if static) |
| `motion_prompt` | `string` | Locked-tripod micro-motion prompt |
| `prompt` | `string` | Full anti-AI 35mm still generation prompt |

### Mode A (`minimalist`) Fields
| Field | Type | Description |
|---|---|---|
| `polarity` | `"DARK" \| "BRIGHT"` | Strict odd=`DARK`, even=`BRIGHT` alternation |
| `caption` | `string` | Optional bottom frameless Songti caption (`""` omits caption & bottom feather; `location_cn` accepted as alias) |
| `overlay_word` | `string` | Arc-curved serif center word (`""` when silent) |
| `overlay_size_px` | `int` | Progressive 1080p font height (e.g., `58 -> 218`, or `84` for outro) |
| `overlay_color` | `string` | `#F4EFE6` on `DARK` shots, `#1B1917` on `BRIGHT` shots |
| `outro_title_en` | `string` | *(Final shot only)* Primary English title for upper-sky lockup |
| `outro_title_cn` | `string` | *(Final shot only)* Optional secondary / CJK title for upper-sky lockup |

### Mode B (`documentary`) Fields
| Field | Type | Description |
|---|---|---|
| `chapter` | `string` | Color-flow thematic chapter name (e.g., `01 · Dawn Hearth`, `02 · Maritime Blue`) |
| `title_cn` | `string` | Single-axis Songti title (`caption` / `location_cn` accepted as fallback) |
| `subtitle_cn` | `string` | *(Final shot only)* Closing poetic subtitle below `title_cn` (`outro_subtitle_cn` accepted as alias) |
| `title_pos` | `[int, int]` | Optional `[cx, by]` pixel override @ 1080p (default `[960, 243]`) to dodge human faces, hats, or statues |
| `keep_unshifted` | `bool` | Optional `true` flag so `align_dome.py --style documentary` preserves native framing (`dy=0`) |

---

## 3. Mandatory Domain & Visual Verification Checklist

Before generating images, verify factual visual details so prompts never hallucinate wrong forms or colors:

1. **Material & Culinary Accuracy**: Never guess broth color, noodle gauge, or glaze sheen from a dish or craft name alone. Verify thick vs. hairline noodles, glossy black fermented herbs vs. clear amber broth, matte vs. celadon glaze, and authentic plating vessels.
2. **Silhouette & Structural Fidelity**: Verify distinctive real silhouettes (e.g., twin five-story octagonal pagodas, upturned swallowtail porcelain-cutwork roof ridges, traditional wooden junk hulls, specific product bevels) before writing prompts.
3. **Zero Duplicate Angles**: Never place two dishes, two bridges, or two similar vessels back-to-back. Interleave tactile surfaces with living subjects and wide architectural or natural horizons.
4. **Title Zone Clearance**: Even with real-world upper-half depth in Mode B, verify `y = 18%–28%` leaves room for the title (or set `title_pos` beside/above a human subject's crown).

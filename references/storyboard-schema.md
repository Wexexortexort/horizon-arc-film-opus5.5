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

Ordered JSON array of `N` shot records matching `cuts.json` 1:1:

| Field | Type | Description |
|---|---|---|
| `shot` | `int` | 1-based shot index (`1 .. N`) |
| `frames` | `int` | Exact integer frame count from `cuts.json` |
| `dur_sec` | `float` | `frames / 24.0` |
| `polarity` | `"DARK" \| "BRIGHT"` | Strict odd=`DARK`, even=`BRIGHT` alternation |
| `scale` | `string` | Category label (e.g., `Macro Material`, `Heritage`, `Gastronomy`, `Engineering`, `Nature`) |
| `caption` | `string` | Optional bottom frameless Songti caption (`""` omits caption & bottom feather; `location_cn` is supported as a backward-compatible alias) |
| `overlay_word` | `string` | Arc-curved serif center word (`""` when silent, or outro title on final shot) |
| `overlay_size_px` | `int` | Progressive 1080p font height (scales smoothly e.g. `58 -> 218`, or `84` for outro) |
| `overlay_color` | `string` | `#F4EFE6` on `DARK` shots, `#1B1917` on `BRIGHT` shots |
| `outro_title_en` | `string` | *(Final shot only)* Primary English title for upper-sky lockup |
| `outro_title_cn` | `string` | *(Final shot only)* Optional secondary / CJK title for upper-sky lockup |
| `motion_mode` | `"static" \| "optical_light_sweep" \| "i2v"` | Chosen animation mode for Phase 4 |
| `motion_seconds` | `int` | Requested I2V clip length (`0` if static) |
| `motion_prompt` | `string` | Locked-tripod micro-motion prompt |
| `prompt` | `string` | Full anti-AI 35mm still generation prompt |

---

## 3. Mandatory Domain & Visual Verification Checklist

Before generating images, verify factual visual details so prompts never hallucinate wrong forms or colors:

1. **Material & Culinary Accuracy**: Never guess colors or preparation from a name alone. Verify whether a traditional dish has black, amber, or green broth, whether a craft finish is matte biscuit, celadon, lacquer, or brushed steel, and describe the real surface grain.
2. **Silhouette & Structural Fidelity**: Verify distinctive real silhouettes (e.g., observatory dome, stepped hillside kiln, covered timber bridge, chamfered hardware edge, botanical vein structure) and omit anything sticking far above the arc.
3. **Zero Duplicate Angles**: Never place two vessels, two bridges, or two similar horizons back-to-back. Interleave macro tactile surfaces with wide architectural, natural, or cosmic horizons.
4. **Clean Upper Space**: Verify no prompt mentions neon signs, hanging lanterns above the dome, towering spires poking above `y = 45%`, or decorative pseudo-characters.

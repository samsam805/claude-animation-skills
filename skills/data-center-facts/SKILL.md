---
name: data-center-facts
description: Makes a sourced explainer animation in the Data Center Facts look - navy, sand-orange and teal, a source line on every fact, and a desert ridge with a sun for the progress bar. Vertical for reels or widescreen for articles, silent. Use when the user runs /data-center-facts or asks for a Data Center Facts or Mohave Skeptic video, or an animation about data center noise, water, cooling or rules.
---

# /data-center-facts

```
┌──────────────────────┐
│      ( BADGE )       │  sand-orange pill
│   A short headline   │  lands word by word
│       ~10 dB         │  teal number that counts
│    ıılIIlıılIIlıı    │  a picture of the thing itself
│  Source: who, when   │  required on every fact
│ /\_/\/\___/\_/\/\__  │  ridge and river
│ ━━━━━━●───────────   │  the sun is the progress bar
└──────────────────────┘
```

## First use
This skill's folder is the "Base directory" Claude Code shows when it loads it.
```bash
SKILL_DIR="<base directory of this skill>"
KIT=$(python3 -c 'import os,sys;print(os.path.realpath(os.path.join(sys.argv[1],"..","..","kit")))' "$SKILL_DIR")
[ -s "$KIT/vendor/gsap.min.js" ] || bash "$KIT/setup.sh"
```
Needs ffmpeg and Node. In a container that already has Chromium and can't download another, skip `setup.sh`:
```bash
npm ci --ignore-scripts --prefix "$KIT" && mkdir -p "$KIT/vendor" && cp "$KIT/node_modules/gsap/dist/gsap.min.js" "$KIT/vendor/"
export HYPERFRAMES_BROWSER_PATH=/path/to/chrome-headless-shell
```

## Steps
1. **Describe it first.** Tell the user what each scene will show and wait for their OK before building.
2. **Facts.** Use only facts the user has given or checked, each with its source. Prefer the original record over news coverage. Never invent a number.
3. **Spec.** Write `<name>.json` (below). `examples/water-cap.json` is a complete one.
4. **Check frames.** `python3 "$SKILL_DIR/build.py" <spec.json> --snap 2,6,11` gives PNGs in a few seconds. Look at one frame from every scene.
5. **Build.** Run it without `--snap` for the mp4 and a contact sheet, and read the sheet.
6. **Hand over** the mp4 path. If the script isn't approved yet, set `draft` so the video says so.

## Spec
```json
{"size": "tall", "draft": "", "scenes": [{"type": "hook", "title": "..."}, {"type": "end"}]}
```
- **`size`**: `tall` (1080x1920) or `wide` (1920x1080). The same scenes work in both.
- **`draft`**: a small line at the top of every frame, such as `"DRAFT, NOT APPROVED"`.
- **`brand`** (optional): `name`, `by`, `link_label`, `link`, `note` for the end card.
- **`hold`**, **`out`** (optional): extra seconds on the last frame, and the output path.

Every scene takes `type`, `dur` (seconds) and `badge`. All but `hook` and `end` need a `source`. Add `"illustration": true` when the picture isn't to scale.

| Type | Shows | Fields |
|---|---|---|
| `hook` | A headline over a rough sound wave that calms when the answer lands | `title`, `answer`, `turn` (seconds in), `claim` (a red card quoting a false claim), `wave: false` |
| `number` | One number counting up | `title`, `value`, `unit`, `prefix`, `suffix`, `note` |
| `drop` | A measured noise drop: the count, the wave shrinking, before and after on one scale | `title`, `before` and `after` as `[low, high]`, `value`, `unit`, `note`, `loudness` (0.5 = half as loud) |
| `limits` | Day turns to night over a home as one limit becomes the other | `title`, `day`, `night`, `day_label`, `night_label`, `note` |
| `compare` | Bars drawn to scale | `title`, `bars` (`label`, `value`, `show`, `color`), `result`, `note` |
| `checklist` | Items ticking on | `title`, `items`, `note` |
| `loops` | Evaporative cooling beside a closed loop, each with a "water lost" gauge | `title`, `open`, `closed` |
| `inside` | A zoom from campus to rack to chip, then the full sealed loop | `title`, `steps` (3 captions), `inset` |
| `seasons` | A cool night on fans, then a hot afternoon with chillers on | `title`, `cool`, `hot`, `note` |
| `tank` | A tank filling to one amount, with a second marked as a slice, to scale | `title`, `unit`, `full` and `slice` (`value`, `label`) |
| `chain` | Parts of a system lighting up with the rule for each | `title`, `parts` (`icon`, `name`, `rule`); icons: `water` `loop` `fans` `home` `total` |
| `end` | The end card | |

## Taste
- Orange is the badge, the loud, or the "before". Teal is the answer. Red is only for quoting a false claim.
- Say what kind of data center it is (cloud, AI, colocation, bitcoin mine). If nobody has said, don't guess.
- Say "Not final" in the source line for draft rules, and "estimates" for a company's own estimate.
- Include the caveat a critic would raise. It fits in `note`.
- Gauges in `loops` and `seasons` have no numbers on purpose. Don't add any without a source.
- With a voiceover, set each scene's `dur` from the recording, then add the sound with ffmpeg.

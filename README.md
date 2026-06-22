# ClaudeDesignDryer-skill

A Claude Code skill that runs the **Ajinomoto Dry Foods Instagram visuals pipeline** end to end, using **Claude Design (web)** for layout and **web ChatGPT (GPT Image 2)** for food photography. Batch-oriented: it produces a whole month's IG calendar (around 9 to 10 posts), not one-off graphics.

> Skill invocation name: **`ig-design-pipeline`** (the GitHub repo is named `ClaudeDesignDryer-skill`).

## What it does

Six steps, A to F, with a pre-flight gate:

- **Step 0 (pre-flight):** confirm the Claude Design system is linked to the distilled artwork style repo so the design agent follows the channel's visual DNA.
- **A** Design agent builds half-baked posts (one per SKU plus 1 to 2 interactive vote/quiz), rotates the variety matrix, returns a photo shot list.
- **B** Write GPT Image 2 prompts (cut-outs on magenta `#FF00FF`; heroes full-bleed 2:3).
- **C** Generate in web ChatGPT, capture via clipboard, verify every image.
- **D** Chroma-key the magenta to transparency.
- **E** Paste the photos back into Claude Design, map them to placeholders, export 1080x1350 JPEGs.
- **F** Download, verify all are 1080x1350, archive to the S: drive.

## Why web ChatGPT, not the API

Step C deliberately uses the GPT Pro subscription quota in web ChatGPT, which is free. The paid image API costs roughly 0.2 USD per image, so the web route is the long-term default, not a stopgap.

## Layout

```
SKILL.md                          trigger hook + survival protocol + 6-step overview + cross-skill rules
distilled-artwork-style-skill/    companion: the channel's visual-DNA style guide + linkage notes
references/
  workflow.md                     detailed A to F steps + field-tested pitfalls
  rules-and-landmines.md          Kaily's 7 landmines + SG-only copy rules + long-term rules
  resilience-and-state.md         survival protocol + malformed-turn defense + state-machine resume
  project-config.md               Ajinomoto specifics: SKUs, handles, archive paths, FY status
scripts/
  chroma_key.py                   PIL magenta key (NEAR=60 FAR=140 + despill)
  set_clip.ps1 / save_clip.ps1    STA clipboard helpers (PNG to/from clipboard)
  capture.js                      window.__cap helpers for capturing ChatGPT output
  state-template.json             per-batch state-machine source of truth
```

## Hard rules (always)

Canvas 1080x1350 (4:5); Ajinomoto lockup locked top-right; halal, no pork; variety matrix (adjacent posts differ on 3+ axes); product name and chips never cover the pack. Kaily naming: `6 CAPSULES` not PODS, `NO SUGAR` not UNSWEETENED, vote green = No Sugar / blue = Less Sugar, no drop-shadow on the Blendy logo, MSG uses the 72g sachet. SG-only: English overlay copy, no Malay overlay text, no Malaysia-only holidays.

## Relationship to other skills

- `dryfood-ig-visuals` (GitHub `EclairAikome/Grillllll-More-`) is the distilled artwork **style** skill. Its `style-guide.md` is the live visual DNA the design agent must follow. Only its Pillow render engine is superseded by this pipeline.
- `gpt-image-2` is the prompt-grammar reference for step B. Read its files; do not call its paid API script.

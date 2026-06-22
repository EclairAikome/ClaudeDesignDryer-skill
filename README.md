# ClaudeDesignDryer-skill

A Claude Code skill that builds a whole month of Instagram posts in one go. It uses Claude Design for the layouts and web ChatGPT for the food photos, and hands you finished 1080x1350 JPEGs at the end.

I wrote it for one product feed, but the flow is general. If you run a monthly social calendar and want Claude to handle the grind, this is the part worth borrowing.

## The flow

The skill works through a fixed pipeline, one step per turn, and checks each result before it moves on.

0. Confirm Claude Design is following your style guide.
1. The Design agent drafts this month's posts and lists the photos it needs.
2. Each photo request becomes a ChatGPT image prompt.
3. ChatGPT generates the photos; the skill saves and verifies them.
4. The magenta backgrounds get keyed out to transparent.
5. The photos go back into Claude Design, which fills the layouts and exports.
6. Download, check the sizes, archive.

Every batch keeps its progress in a small JSON file. If a run stops halfway, the next one resumes from the exact step it left off, not from scratch.

## Why web ChatGPT, not the API

The web app runs on your GPT subscription, so the images cost nothing. The API is about $0.20 a picture. Over a month that adds up, so the skill stays in the browser.

## Inside

```
SKILL.md                          what Claude reads first: the trigger and the rules
distilled-artwork-style-skill/    your style guide, treated as the source of truth
references/                       the detail: every step, the traps, the project setup
scripts/                          chroma-key, clipboard helpers, capture helper, state file
```

## Making it your own

The client-specific bits live in `references/`: the brand names, the file paths, the list of mistakes to never repeat. Replace those and point Step 0 at your own style guide, and the pipeline runs for a different feed.

The style guide sits in its own repo, linked to Claude Design, so the design agent reads it on every job and calls out anything that breaks the rules.

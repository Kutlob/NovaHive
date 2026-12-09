# Show The Receipt: AI Side-Income YouTube Channel

> **AI side income. Real numbers.** A YouTube channel that teaches people to make money with
> AI tools by building real things on camera and ending every video with **The Receipt**:
> time, cost and what it actually earned.

## What's here

| File | What it is |
|---|---|
| [`01_CHANNEL_BLUEPRINT.md`](01_CHANNEL_BLUEPRINT.md) | Positioning, audience, pillars, formats, monetisation ladder, compliance, brand, weekly workflow, kit, 90-day plan, KPIs |
| [`02_CONTENT_CALENDAR.md`](02_CONTENT_CALENDAR.md) | First 12 weeks of episodes, Shorts bank, community posts, search targets |
| [`episodes/EP01-first-digital-product/SCRIPT.md`](episodes/EP01-first-digital-product/SCRIPT.md) | Full timed script for Episode 1 with A-roll / screen / B-roll / SFX cues |
| [`episodes/EP01-first-digital-product/SHORTS.md`](episodes/EP01-first-digital-product/SHORTS.md) | 3 Shorts cut from Episode 1, shot by shot |
| [`episodes/EP01-first-digital-product/PUBLISH_KIT.md`](episodes/EP01-first-digital-product/PUBLISH_KIT.md) | Titles, thumbnail variants, description + chapters, tags, pinned comment, community post, email, upload settings |
| [`episodes/EP01-first-digital-product/thumbnail.png`](episodes/EP01-first-digital-product/thumbnail.png) | Thumbnail draft (1280×720); drop in the host photo |
| [`episodes/EP02-5-ai-hustles-tested/SCRIPT.md`](episodes/EP02-5-ai-hustles-tested/SCRIPT.md) | Episode 2 script: 5 viral AI hustles tested and graded, with prediction vs result for each |
| [`episodes/EP02-5-ai-hustles-tested/SHORTS.md`](episodes/EP02-5-ai-hustles-tested/SHORTS.md) · [`PUBLISH_KIT.md`](episodes/EP02-5-ai-hustles-tested/PUBLISH_KIT.md) · [`thumbnail.png`](episodes/EP02-5-ai-hustles-tested/thumbnail.png) | Episode 2 Shorts, publish kit and thumbnail draft |
| [`episodes/EP02-5-ai-hustles-tested/scorecard/`](episodes/EP02-5-ai-hustles-tested/scorecard/) | The Hustle Scorecard: 2-page PDF + spreadsheet (CSV with formulas) given away in Episode 2 |
| [`episodes/EP01-first-digital-product/AVATAR_CLIPS.md`](episodes/EP01-first-digital-product/AVATAR_CLIPS.md) · [`EP02 …/AVATAR_CLIPS.md`](episodes/EP02-5-ai-hustles-tested/AVATAR_CLIPS.md) | Both episodes split into 30-second AI-presenter clips |
| Canva | EP01 explainer deck: https://canva.link/cd24e3z8ob7mv8x · EP01 avatar intro: https://www.canva.com/V/VAHdN3w-urk |
| [`lead-magnet/AI_Side_Hustle_Starter_Kit.pdf`](lead-magnet/AI_Side_Hustle_Starter_Kit.pdf) | The free product built in Episode 1: 40 prompts + weekend launch plan (8-page PDF) |
| [`gumroad-covers/`](gumroad-covers/README.md) | Gumroad cover images and square thumbnails for both free products |
| [`lead-magnet/STARTER_KIT.md`](lead-magnet/STARTER_KIT.md) | Same kit as Markdown (for Notion / Google Docs) |
| [`templates/EPISODE_TEMPLATE.md`](templates/EPISODE_TEMPLATE.md) | Blank template for every future episode |

## Rebuilding the kit and thumbnail

```bash
cd ai-channel/lead-magnet
python3 build_kit.py   # edit prompts in this file, then regenerate
node render.js         # needs Playwright + Chromium; writes the PDF and thumbnail.png
```

## Before Episode 1 goes live

1. Do the build for real and record it; replace every `[FILL]` in the script with your own numbers.
2. Test each prompt in the kit yourself and cut or fix any that don't work.
3. The kit is listed on Gumroad at https://pusoetsile.gumroad.com/l/xfchjo (draft): upload the PDF under Content, add a cover, then publish.
4. Swap the thumbnail placeholder for a real photo.

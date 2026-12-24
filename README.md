# Competitor Ad Copy Gap Analysis (Claude Skill)

[![Tests](https://github.com/sproutsfyi/competitor-ad-copy-gap-analysis/actions/workflows/tests.yml/badge.svg)](https://github.com/sproutsfyi/competitor-ad-copy-gap-analysis/actions/workflows/tests.yml)
[![Latest release](https://img.shields.io/github/v/release/sproutsfyi/competitor-ad-copy-gap-analysis)](https://github.com/sproutsfyi/competitor-ad-copy-gap-analysis/releases/latest)
[![MIT license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

A free [Claude Code](https://claude.com/claude-code) skill that compares your ad copy with your competitors' ads on **Meta and TikTok over the last 90 days**. It ranks the hooks and buyer objections they use and you don't, for the US and Canada in English and French, and writes five creative briefs to test.

**[Product page](https://sprouts.fyi/competitor-ad-copy-gap-analysis)** · **[Documentation](https://sproutsfyi.github.io/competitor-ad-copy-gap-analysis/)** · **[Free API key](https://sprouts.fyi/auth/github)**

![Share of voice chart by Sprouts across 11 hook angles, competitors against the sample brand, for US English ads. Mechanism or curiosity: competitors 62%, brand 34%, table stakes missing, opportunity 34.9. Authority or science: 28% against 15%, parity gap, 17.0. Offer or price: competitors 12%, brand 44%, over-indexed. Urgency or scarcity: 0% and 0%, whitespace, 14.0.](docs/assets/competitor-gap-share-of-voice.png)

*Real output from the bundled sample ads (`fixtures/`). Sample data, illustrative only.*

## Privacy and security
- **Names are hashed on your computer:** Your brand and competitor names are hashed locally (`brand_...`, `competitor_...`) and website URLs are checked (SSRF protection) before any network request runs.
- **Hidden instructions are blocked:** Prompt-injection text and spreadsheet formulas inside competitor ads are stopped on your computer.

## 3-Minute Quickstart

### 1. Get Your Free Sprouts API Key
Sign in with GitHub at **https://sprouts.fyi/auth/github** and copy your `sk_live_...` key. Your GitHub account must be at least 30 days old. The same key works for the Creative Fatigue Decay Forecaster.

### 2. Install the Skill
```bash
git clone https://github.com/sproutsfyi/competitor-ad-copy-gap-analysis.git ~/.claude/skills/competitor-ad-copy-gap-analysis
pip install httpx beautifulsoup4
```

### 3. Connect Sprouts MCP Server (Skip if Already Connected)
```bash
claude mcp add --transport http sprouts https://sprouts.fyi/mcp --header "Authorization: Bearer sk_live_YOUR_KEY"
```

## 30-Second Test
Open Claude Code (or Claude Desktop **Code** tab) and type:
> Run `/competitor-ad-copy-gap-analysis` using `fixtures/sample_brand_ads.csv` and `fixtures/sample_competitor_ads.json` for Geo **US** and Language **EN**.

*(To test French localization for Quebec/Canada, ask for Geo **CA** and Language **FR**.)*

## Optional Manual Upload Formats (`.csv`, `.json`, or `.txt`)

> **No files required:** You can run this skill with just your **Brand Name / Website URL** and **Competitor Name(s) / URLs**. Manual exports below are completely optional for deeper 90-day volume.

- **CSV columns:** `copy_text` *(required; also accepts `ad_copy`, `primary_text`, `body`, `transcript`)*, `brand`, `platform` (`meta` or `tiktok`), `active_days` *(or `start_date` in `YYYY-MM-DD`)*, `ad_format` (`ugc`, `video`, `static`, `carousel`).
- **JSON format:** Array of objects with `brand`, `platform`, `active_days`, `ad_format`, and `copy_text`.
- **TXT format:** One ad script or headline per line.

## Screenshots

![Ranked gap tables. Hook angles: Mechanism or curiosity 34.9, Authority or science 17.0, Urgency or scarcity 14.0, Comparison 11.2, Problem agitation 8.5, Founder story 8.4, Contrarian 8.2. Objections: Past failure or tried it before 22.2, Skepticism or trust 17.0.](docs/assets/competitor-gap-ranked-gaps.png)

*Hook-angle and objection gaps ranked by opportunity score, with how many competitors use each one.*

![Creative brief 1 of 5 targeting the Mechanism or curiosity angle for a Meta UGC ad: hook, three-step body structure, handheld 9:16 visual direction, Learn more CTA, evidence from 4 competitor concepts running a median 64.5 days, and a test design with hook rate as the primary metric.](docs/assets/competitor-gap-creative-brief.png)

*One of the five briefs: hook, body, visuals and CTA, the evidence behind it and how to test it.*

![Terminal output of the local ingest script: 4 brand ads and 6 competitor ads ready, and one competitor ad as the server receives it, with the advertiser replaced by the one-way code competitor_44a4873fec.](docs/assets/competitor-gap-local-sanitizer.png)

*Step 1 runs on your computer. Brand and competitor names become one-way codes before analysis.*

## What you get

- **Share of voice** across 11 hook angles, your brand against competitors, weighted by how long each ad keeps running
- **Ranked gaps** for hook angles and 6 buyer objections, each typed as parity gap, table stakes, whitespace or over-indexed, with an opportunity score (0-100) and an evidence grade
- **Format blindspots** by platform and format
- **5 ready-to-shoot creative briefs** with hook, body, visual direction, CTA and a test design

## FAQ

### What is an ad copy gap analysis?
It compares the messages in your ads with the messages in your competitors' ads to find what they say that you do not. This skill does it by hook angle, buyer objection and ad format, weighted by how long each ad has kept running.

### Which platforms, countries and languages does it cover?
Meta (Facebook and Instagram) and TikTok ads, in the United States or Canada, in English or French, including Quebec French.

### Do I need to upload ad exports?
No. Your brand name and website and your competitors' names or websites are enough. CSV, JSON or TXT exports are optional and give a deeper 90-day read.

### How is the opportunity score calculated?
It multiplies demand, how absent your brand is, how many competitors use the angle, how many of their ads have scaled, and how confident the sample is, on a 0 to 100 scale. Whitespace that nobody runs is capped at 40 because it is untested.

### Why does it use ad longevity instead of spend or ROAS?
Competitor spend and ROAS are private. An ad that keeps running for weeks is public evidence that the advertiser keeps paying for it. Longevity is compared within each advertiser, and ads under 21 days old are treated as still in test.

### Are brand and competitor names sent to the server?
No. The local script replaces brand and competitor names with one-way codes, checks every website address before any request, and blocks hidden instructions inside ad text.

### Can it predict competitor ROAS or revenue?
No. It reads public and exported ad copy and how long ads run. It does not estimate private spend, revenue or ROAS.

More answers are in the [documentation](https://sproutsfyi.github.io/competitor-ad-copy-gap-analysis/#faq).

## More free skills from Sprouts

- [Unslop: Growth Marketing](https://github.com/sproutsfyi/unslop-growth-marketing): finds and fixes AI slop in ads, landing pages, email, push, dashboards and decks. No key.
- [ClipLens](https://github.com/sproutsfyi/cliplens): turns YouTube, TikTok and Instagram links into checked transcripts, exact quotes and growth insights. No key.
- [Next Dollar](https://github.com/sproutsfyi/next-dollar): shows which channel, ad set or placement should get your next ad dollar.
- [Creative Fatigue Decay Forecaster](https://github.com/sproutsfyi/creative-fatigue-decay-forecaster): shows which Meta ads are wearing out, why, and how many days each has left.

## About

Made by [Sprouts](https://sprouts.fyi). Questions and bugs: [open an issue](https://github.com/sproutsfyi/competitor-ad-copy-gap-analysis/issues/new/choose) or read [CONTRIBUTING.md](CONTRIBUTING.md). If a brief from this skill made it into your test plan, a star helps other creative strategists find it.

License: [MIT](LICENSE).

# Competitor Ad Copy Gap Analysis (Claude Skill)

Discover which psychological hooks, objection-handling mechanisms, and creative formats your competitors have been scaling on **Meta & TikTok over the last 90 days**—and spot the exact **Blue Ocean messaging gaps** your brand is missing across **US & Canada (`EN` & `FR`)**.

**[Product page](https://sprouts.fyi/competitor-ad-copy-gap-analysis)** · **[Documentation](https://sproutsfyi.github.io/competitor-ad-copy-gap-analysis/)** · **[Free API key](https://sprouts.fyi/auth/github)** · Sister skill: [Creative Fatigue Decay Forecaster](https://sprouts.fyi/creative-fatigue-decay-forecaster) · More from [Sprouts Ventures](https://sprouts.fyi/)

![Share of voice chart by Sprouts Ventures across 11 hook angles, competitors against the sample brand, for US English ads. Mechanism or curiosity: competitors 62%, brand 34%, table stakes missing, opportunity 34.9. Authority or science: 28% against 15%, parity gap, 17.0. Offer or price: competitors 12%, brand 44%, over-indexed. Urgency or scarcity: 0% and 0%, whitespace, 14.0.](docs/assets/competitor-gap-share-of-voice.png)

*Real output from the bundled sample ads (`fixtures/`). Sample data, illustrative only.*

## Privacy & Security Built In
- **Local identifier hashing & SSRF protection:** Your brand and competitor names are hashed locally (`brand_...`, `competitor_...`) and website URLs are validated against SSRF before any network request runs.
- **Ad-copy prompt-injection shield:** Adversarial strings or spreadsheet formulas hidden inside competitor ads are blocked automatically on your machine.

## 3-Minute Quickstart

### 1. Get Your Free Sprouts API Key
Sign in with GitHub at **https://sprouts.fyi/auth/github** and copy your `sk_live_...` key. *(Already using another Sprouts skill? Your existing key works automatically—up to 2 skills are free forever!)*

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

*(To test French localization for Quebec/Canada, ask for Geo **CA** and Language **FR**!)*

## Optional Manual Upload Formats (`.csv`, `.json`, or `.txt`)

> **No files required:** You can run this skill with just your **Brand Name / Website URL** and **Competitor Name(s) / URLs**. Manual exports below are completely optional for deeper 90-day volume.

- **CSV columns:** `copy_text` *(required — also accepts `ad_copy`, `primary_text`, `body`, `transcript`)*, `brand`, `platform` (`meta` or `tiktok`), `active_days` *(or `start_date` in `YYYY-MM-DD`)*, `ad_format` (`ugc`, `video`, `static`, `carousel`).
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

Answers to common questions (platforms and markets, which angles and objections it checks, how the opportunity score works, privacy) are on the [product page](https://sprouts.fyi/competitor-ad-copy-gap-analysis#faq) and in the [documentation](https://sproutsfyi.github.io/competitor-ad-copy-gap-analysis/#faq).

MIT licensed.

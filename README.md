# Competitor Ad Copy Gap Analysis (Claude Skill)

Discover which psychological hooks, objection-handling mechanisms, and creative formats your competitors have been scaling on **Meta & TikTok over the last 90 days**—and spot the exact **Blue Ocean messaging gaps** your brand is missing across **US & Canada (`EN` & `FR`)**.

## Privacy & Security Built In
- **Local identifier hashing & SSRF protection:** Your brand and competitor names are hashed locally (`brand_...`, `competitor_...`) and website URLs are validated against SSRF before any network request runs.
- **Ad-copy prompt-injection shield:** Adversarial strings or spreadsheet formulas hidden inside competitor ads are blocked automatically on your machine.

## 3-Minute Quickstart

### 1. Get Your Free Sprouts API Key
Sign in with GitHub at **https://sprouts.fyi/auth/github** and copy your `sk_live_...` key. *(Already using another Sprouts skill? Your existing key works automatically—up to 2 skills are free forever!)*

### 2. Install the Skill
```bash
git clone https://github.com/sproutsfyi/competitor-ad-copy-gap-analysis.git/sproutsfyi/competitor-ad-copy-gap-analysis.git ~/.claude/skills/competitor-ad-copy-gap-analysis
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

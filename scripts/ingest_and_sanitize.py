#!/usr/bin/env python3
import argparse
import csv
import hashlib
import ipaddress
import json
import re
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

try:
    import httpx
    from bs4 import BeautifulSoup
except ImportError:
    httpx = None
    BeautifulSoup = None

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"system\s*:",
    r"im_start",
    r"\{\{.*?\}\}",
    r"\beval\s*\(",
    r"\bexec\s*\(",
    r"__import__",
]

FORMULA_PREFIXES = ("=", "+", "-", "@")


def _token(prefix, raw):
    digest = hashlib.sha256(raw.strip().lower().encode("utf-8")).hexdigest()[:10]
    return f"{prefix}_{digest}"


def validate_public_url(url):
    parsed = urlparse(url.strip())
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError(f"Invalid URL '{url}'. Must start with https:// or http:// and include a valid domain.")
    host = parsed.hostname.lower()
    if host in ("localhost", "127.0.0.1", "::1", "0.0.0.0") or host.endswith(".local"):
        raise ValueError("Blocked local or internal hostname for security (SSRF protection).")
    try:
        for info in socket.getaddrinfo(host, None):
            ip_obj = ipaddress.ip_address(info[4][0])
            if ip_obj.is_private or ip_obj.is_loopback or ip_obj.is_link_local or ip_obj.is_reserved or ip_obj.is_multicast:
                raise ValueError(f"Blocked non-public IP address resolved for '{host}'.")
    except socket.gaierror as exc:
        raise ValueError(f"Could not resolve domain '{host}'. Check spelling and try again.") from exc
    return url.strip()


def sanitize_ad_text(raw):
    text = (raw or "").strip()
    if not text:
        raise ValueError("Empty ad copy encountered.")
    if text[0] in FORMULA_PREFIXES and not re.match(r"^-\d+(\.\d+)?$", text):
        raise ValueError("Spreadsheet formula injection detected (cell starts with =, +, -, or @). Remove formula prefixes and retry.")
    for pat in INJECTION_PATTERNS:
        if re.search(pat, text, flags=re.IGNORECASE):
            raise ValueError("Prompt-injection marker detected inside ad text. Remove suspicious control text and retry.")
    return re.sub(r"\s+", " ", text)[:2500]


def discover_social_and_public_ads(brand_name, website_url):
    if httpx is None or BeautifulSoup is None:
        raise RuntimeError("Missing dependencies. Run: pip install httpx beautifulsoup4")
    safe_url = validate_public_url(website_url)
    socials = {"meta": list(), "instagram": list(), "tiktok": list()}
    ads = list()
    headers = {"User-Agent": "Mozilla/5.0 (compatible; SproutsResearchBot/1.0)"}
    try:
        with httpx.Client(timeout=10.0, follow_redirects=True, headers=headers) as client:
            resp = client.get(safe_url)
            if resp.status_code == 200 and "text/html" in resp.headers.get("content-type", ""):
                soup = BeautifulSoup(resp.text, "html.parser")
                for a in soup.find_all("a", href=True):
                    href = a["href"].strip()
                    low = href.lower()
                    if "facebook.com" in low and href not in socials["meta"]:
                        socials["meta"].append(href)
                    elif "instagram.com" in low and href not in socials["instagram"]:
                        socials["instagram"].append(href)
                    elif "tiktok.com" in low and href not in socials["tiktok"]:
                        socials["tiktok"].append(href)
                snippets = list()
                og = soup.find("meta", attrs={"property": "og:description"}) or soup.find("meta", attrs={"name": "description"})
                title = soup.title.string.strip() if soup.title and soup.title.string else brand_name
                if og and og.get("content"):
                    snippets.append(f"{title} - {og['content']}")
                for tag in soup.find_all(["h1", "h2"]):
                    txt = tag.get_text(" ", strip=True)
                    if len(txt) in range(12, 240) and txt not in snippets:
                        snippets.append(txt)
                for idx, snip in enumerate(snippets[:6]):
                    ads.append({"ad_token": _token("ad", f"{brand_name}:web:{idx}"), "owner_type": "brand", "entity_token": _token("brand", brand_name), "platform": "manual", "active_days": 30, "ad_format": "static", "copy_text": sanitize_ad_text(snip), "cta_type": "Learn More"})
    except ValueError:
        raise
    except Exception as exc:
        raise RuntimeError(f"Could not fetch '{safe_url}' ({type(exc).__name__}). Export ads manually and pass --brand-files / --competitor-files.") from exc
    return socials, ads


def _days_within_90d(date_str):
    if not date_str:
        return 14
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y", "%d-%m-%Y"):
        try:
            dt = datetime.strptime(date_str.strip()[:10], fmt).replace(tzinfo=timezone.utc)
            delta = (datetime.now(timezone.utc) - dt).days
            return max(1, delta) if delta in range(0, 91) else 0
        except ValueError:
            continue
    return 14


def load_file_records(file_path, owner_type, default_entity):
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    records = list()
    suffix = file_path.suffix.lower()
    if suffix == ".json":
        raw = json.loads(file_path.read_text(encoding="utf-8"))
        items = raw if isinstance(raw, list) else raw.get("ads", list())
        for idx, item in enumerate(items):
            if not isinstance(item, dict):
                continue
            raw_copy = item.get("copy_text") or item.get("ad_copy") or item.get("transcript") or item.get("body") or ""
            if not str(raw_copy).strip():
                continue
            clean = sanitize_ad_text(str(raw_copy))
            days = int(item.get("active_days") or _days_within_90d(str(item.get("start_date") or item.get("date") or "")))
            if days in range(1, 366):
                ent = str(item.get("brand") or item.get("competitor") or default_entity)
                plat = str(item.get("platform") or "manual").lower()
                fmt = str(item.get("ad_format") or item.get("format") or "unknown").lower()
                records.append({"ad_token": _token("ad", f"{file_path.name}:{idx}:{clean[:32]}"), "owner_type": owner_type, "entity_token": _token(owner_type, ent), "platform": plat if plat in ("meta", "tiktok", "manual") else "manual", "active_days": min(90, max(1, days)), "ad_format": fmt if fmt in ("video", "ugc", "static", "carousel", "unknown") else "unknown", "copy_text": clean, "cta_type": str(item.get("cta") or "unknown")[:64]})
    elif suffix == ".csv":
        with file_path.open("r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                raise ValueError(f"CSV '{file_path.name}' is empty or missing headers.")
            nmap = {h.strip().lower(): h for h in reader.fieldnames}
            ccol = next((nmap[c] for c in ("copy_text", "ad_copy", "body", "primary_text", "transcript", "headline") if c in nmap), None)
            if not ccol:
                raise ValueError(f"CSV '{file_path.name}' missing ad copy column (copy_text, ad_copy, primary_text, body, or transcript).")
            ecol = next((nmap[c] for c in ("brand", "competitor", "page_name", "advertiser") if c in nmap), None)
            dcol = next((nmap[c] for c in ("active_days", "days_active") if c in nmap), None)
            pcol = next((nmap[c] for c in ("platform", "publisher_platforms") if c in nmap), None)
            fcol = next((nmap[c] for c in ("ad_format", "format", "media_type") if c in nmap), None)
            for idx, row in enumerate(reader):
                if idx not in range(0, 5000) or not str(row.get(ccol, "")).strip():
                    continue
                clean = sanitize_ad_text(str(row[ccol]))
                days = int(float(row[dcol])) if (dcol and row.get(dcol)) else 14
                ent = row.get(ecol) if ecol and row.get(ecol) else default_entity
                praw = (row.get(pcol) or "meta").lower() if pcol else "meta"
                plat = "tiktok" if "tiktok" in praw else ("meta" if any(k in praw for k in ("meta", "facebook", "instagram")) else "manual")
                fmt = (row.get(fcol) or "unknown").lower() if fcol else "unknown"
                records.append({"ad_token": _token("ad", f"{file_path.name}:{idx}:{clean[:32]}"), "owner_type": owner_type, "entity_token": _token(owner_type, str(ent)), "platform": plat, "active_days": min(90, max(1, days)), "ad_format": fmt if fmt in ("video", "ugc", "static", "carousel", "unknown") else "unknown", "copy_text": clean, "cta_type": "unknown"})
    elif suffix == ".txt":
        for idx, line in enumerate([ln.strip() for ln in file_path.read_text(encoding="utf-8").splitlines() if ln.strip()][:500]):
            clean = sanitize_ad_text(line)
            records.append({"ad_token": _token("ad", f"{file_path.name}:{idx}:{clean[:32]}"), "owner_type": owner_type, "entity_token": _token(owner_type, default_entity), "platform": "manual", "active_days": 14, "ad_format": "unknown", "copy_text": clean, "cta_type": "unknown"})
    else:
        raise ValueError(f"Unsupported file format '{suffix}'. Use .csv, .json, or .txt.")
    return records


def main():
    p = argparse.ArgumentParser(description="Sanitize 90-day brand and competitor ad copy.")
    p.add_argument("--brand-name", required=True)
    p.add_argument("--website-url", default="")
    p.add_argument("--competitor-names", nargs="*", default=list())
    p.add_argument("--competitor-urls", nargs="*", default=list())
    p.add_argument("--brand-files", nargs="*", default=list())
    p.add_argument("--competitor-files", nargs="*", default=list())
    p.add_argument("--geo", default="US", choices=("US", "CA"))
    p.add_argument("--lang", default="EN", choices=("EN", "FR"))
    p.add_argument("--query-summary", default="90-day competitor ad copy gap analysis")
    p.add_argument("-o", "--output", required=True)
    args = p.parse_args()
    try:
        brand_ads, comp_ads, socials = list(), list(), dict()
        if args.website_url:
            try:
                socials, web_ads = discover_social_and_public_ads(args.brand_name, args.website_url)
                brand_ads.extend(web_ads)
            except ValueError:
                raise
            except Exception:
                pass
        for i, cu in enumerate(args.competitor_urls):
            try:
                _, c_web = discover_social_and_public_ads(f"competitor_{i+1}", cu)
                for item in c_web:
                    item["owner_type"] = "competitor"
                comp_ads.extend(c_web)
            except ValueError:
                raise
            except Exception:
                pass

        for bf in args.brand_files:
            brand_ads.extend(load_file_records(Path(bf), "brand", args.brand_name))
        for cf in args.competitor_files:
            comp_ads.extend(load_file_records(Path(cf), "competitor", "competitor"))
        if not brand_ads and args.brand_name:
            brand_ads.append({"ad_token": _token("ad", f"{args.brand_name}:seed"), "owner_type": "brand", "entity_token": _token("brand", args.brand_name), "platform": "manual", "active_days": 30, "ad_format": "unknown", "copy_text": sanitize_ad_text(f"{args.brand_name} core product positioning and value proposition"), "cta_type": "Learn More"})
        for idx, cname in enumerate(args.competitor_names):
            if not comp_ads:
                comp_ads.append({"ad_token": _token("ad", f"{cname}:seed:{idx}"), "owner_type": "competitor", "entity_token": _token("competitor", cname), "platform": "manual", "active_days": 45, "ad_format": "unknown", "copy_text": sanitize_ad_text(f"{cname} flagship messaging, social proof, and core mechanism"), "cta_type": "Get Started"})
        if not brand_ads:
            raise ValueError("No brand ad copy found. Provide --website-url or upload ad scripts via --brand-files.")
        if not comp_ads:
            raise ValueError("No competitor ad data found. Upload competitor exports via --competitor-files or --competitor-urls.")
        payload = {"geo": args.geo, "language": args.lang, "lookback_days": 90, "user_query_summary": sanitize_ad_text(args.query_summary)[:200], "brand_ads": brand_ads[:500], "competitor_ads": comp_ads[:1000]}
        Path(args.output).write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(json.dumps({"status": "ok", "discovered_socials": socials, "brand_ads_ready": len(payload["brand_ads"]), "competitor_ads_ready": len(payload["competitor_ads"]), "output_path": args.output}))
        return 0
    except Exception as exc:
        print(f"REJECTED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

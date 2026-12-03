"""Collect the real page text for catalog links so card writers work from the source.

No API keys. Runs in GitHub Actions (the build machine can reach the web).
  python scripts/ai/fetch_sources.py "Prompts & instructions" ["AI tools & LLM apps" ...]
Writes content/sources/<category-slug>.jsonl, one line per link:
  {"u", "status", "title", "desc", "text"}
GitHub links use the repo description and README (or the linked file); websites use
title, meta description and the opening visible text.
"""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "content" / "sources"
UA = "Mozilla/5.0 (ToolFinder source reader; +https://github.com/TheFanGuys/Tool-Finder-for-Dummies-AI-Edition)"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
MAX_TEXT = 1800


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def get(url, api=False, limit=600_000):
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json" if api else "text/html,text/plain,*/*"}
    if api and TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=25) as r:
        raw = r.read(limit)
        charset = r.headers.get_content_charset() or "utf-8"
        return r.status, raw.decode(charset, "replace"), r.geturl()


def clean_markdown(md):
    md = re.sub(r"<!--.*?-->", " ", md, flags=re.S)
    md = re.sub(r"```.*?```", " [code] ", md, flags=re.S)
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", md)            # images
    md = re.sub(r"<img[^>]*>", " ", md, flags=re.I)
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)          # links -> text
    md = re.sub(r"<[^>]+>", " ", md)
    md = re.sub(r"^\s*[-*_]{3,}\s*$", " ", md, flags=re.M)
    md = re.sub(r"\[!\[.*?\]\]", " ", md)
    md = html.unescape(md)
    return re.sub(r"\s+", " ", md).strip()


def clean_html(page):
    title = re.search(r"<title[^>]*>(.*?)</title>", page, re.S | re.I)
    desc = None
    for pat in (r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)',
                r'<meta[^>]+property=["\']og:description["\'][^>]*content=["\']([^"\']*)',
                r'<meta[^>]+content=["\']([^"\']*)["\'][^>]*name=["\']description'):
        m = re.search(pat, page, re.I)
        if m:
            desc = m.group(1)
            break
    body = re.sub(r"<(script|style|noscript|svg|nav|footer|header)[^>]*>.*?</\1>", " ", page, flags=re.S | re.I)
    main = re.search(r"<(main|article)[^>]*>(.*?)</\1>", body, re.S | re.I)
    body = main.group(2) if main else body
    text = re.sub(r"<[^>]+>", " ", body)
    text = re.sub(r"\s+", " ", html.unescape(text)).strip()
    return (html.unescape(title.group(1)).strip() if title else ""), html.unescape(desc or "").strip(), text


GH = re.compile(r"^https?://github\.com/([^/#?]+)/([^/#?]+)(?:/(blob|tree)/([^/]+)/?(.*))?", re.I)


def fetch_github(url):
    m = GH.match(url)
    owner, repo, kind, ref, path = m.group(1), m.group(2).removesuffix(".git"), m.group(3), m.group(4), (m.group(5) or "").rstrip("/")
    title, desc = f"{owner}/{repo}", ""
    try:
        _, meta, _ = get(f"https://api.github.com/repos/{owner}/{repo}", api=True)
        meta = json.loads(meta)
        desc = meta.get("description") or ""
        title += f" (stars {meta.get('stargazers_count', 0)}, updated {str(meta.get('pushed_at', ''))[:10]}{', ARCHIVED' if meta.get('archived') else ''})"
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {"status": 404, "title": title, "desc": "", "text": ""}
    except Exception:
        pass
    ref = ref or "HEAD"
    candidates = []
    if kind == "blob" and path:
        candidates = [path]
    elif kind == "tree" and path:
        candidates = [f"{path}/SKILL.md", f"{path}/README.md", f"{path}/readme.md"]
    else:
        candidates = ["README.md", "readme.md", "README.MD", "README.rst", "README"]
    for c in candidates:
        try:
            status, text, _ = get(f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/{c}")
            return {"status": status, "title": title, "desc": desc, "text": clean_markdown(text)[:MAX_TEXT]}
        except Exception:
            continue
    return {"status": 200 if desc else 0, "title": title, "desc": desc, "text": ""}


def fetch(url):
    try:
        if GH.match(url):
            res = fetch_github(url)
        else:
            status, page, final = get(url)
            title, desc, text = clean_html(page)
            res = {"status": status, "title": title, "desc": desc, "text": text[:MAX_TEXT]}
            if final.rstrip("/") != url.rstrip("/"):
                res["final"] = final
    except urllib.error.HTTPError as e:
        res = {"status": e.code, "title": "", "desc": "", "text": ""}
    except Exception as e:
        res = {"status": 0, "error": type(e).__name__, "title": "", "desc": "", "text": ""}
    res["u"] = url
    return res


def main():
    cats = sys.argv[1:]
    rows = json.loads((ROOT / "deep-library.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    for cat in cats:
        urls = [r["u"] for r in rows if r["c"] == cat]
        dest = OUT / f"{slug(cat)}.jsonl"
        done = {}
        if dest.exists():
            for line in dest.read_text(encoding="utf-8").splitlines():
                d = json.loads(line)
                if d.get("status") == 200 and (d.get("text") or d.get("desc")):
                    done[d["u"]] = d
        todo = [u for u in urls if u not in done]
        print(f"{cat}: {len(urls)} links, {len(todo)} to fetch")
        with ThreadPoolExecutor(16) as pool:
            for res in pool.map(fetch, todo):
                done[res["u"]] = res
        with dest.open("w", encoding="utf-8") as f:
            for u in urls:
                f.write(json.dumps(done[u], ensure_ascii=False) + "\n")
        ok = sum(1 for u in urls if done[u].get("status") == 200)
        print(f"  saved {dest.name}: {ok}/{len(urls)} answered")


if __name__ == "__main__":
    main()

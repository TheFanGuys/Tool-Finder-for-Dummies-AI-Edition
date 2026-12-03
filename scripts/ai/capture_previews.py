"""Take a real screenshot of each catalog link's own page and attach it to the card.

No API keys. Runs in GitHub Actions with Playwright Chromium.
  python scripts/ai/capture_previews.py "Prompts & instructions" [--retry] [--limit N]

For each entry in the category without an image:
  - opens the link in a real browser (desktop size), waits for it to settle
  - rejects error pages, login walls, bot challenges, blank pages and off-site redirects
  - saves a small WebP to assets/previews/<category>/<id>.webp and sets the card's "i" field
Writes content/previews/<category>.json with the outcome for every link, and
content/previews/<category>-sheet-N.jpg, contact sheets of 48 for a quick visual check.
"""
import hashlib
import io
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image, ImageDraw, ImageStat
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
CHALLENGE = re.compile(r"just a moment|attention required|access denied|verify you are human|are you a robot|"
                       r"checking your browser|captcha|page not found|404 not found|403 forbidden|"
                       r"sign in to continue|log in to continue|log in or sign up|enable javascript and cookies", re.I)


# Signs that a domain expired and now shows something unrelated: gambling, adult, parked or for-sale pages.
STRONG = re.compile(r"\bcasino|slot online|\bjudi\b|togel|\bgacor\b|bocoran|paito|prediksi|game b[aà]i|"
                    r"domain (is )?for sale|buy this domain|this domain (may be|is) for sale|domain name like this|"
                    r"registered at namecheap|for sale \| spaceship|hugedomains|parked free|sportsbook|\bporn|\bxxx\b|"
                    r"parklogic|this page has been created by|has been sunset|has been shut ?down|is shutting down|"
                    r"we(?:'ve| have) shut down|no longer (?:available|maintained|accepting new)|has been discontinued", re.I)
WEAK = re.compile(r"^(coming soon|launching soon|under construction|website coming soon)\b|\bslots?\b|\bbetting\b", re.I)


def looks_hijacked(url, title, body):
    title, body = (title or "").strip(), (body or "").strip()
    if host(url) in ("github.com", "huggingface.co", "arxiv.org", "amazon.com", "raw.githubusercontent.com"):
        return False  # big platforms can't be parked or taken over; their titles just repeat the project name
    if STRONG.search(title) or STRONG.search(body[:1500]):
        return True
    if WEAK.search(title):
        return True
    t = title.lower().removeprefix("www.")
    # Title is just the bare domain and the page says almost nothing: typical parked or placeholder page.
    return bool(t) and t == host(url) and 0 < len(body) < 300


TEMPORARY = re.compile(r"Timeout|HTTP 429|HTTP 5\d\d|mostly blank|almost no content|closed|ERR_CONNECTION|ERR_TIMED_OUT", re.I)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def host(u):
    return (urlsplit(u).hostname or "").lower().removeprefix("www.")


def same_site(a, b):
    ha, hb = host(a), host(b)
    return ha == hb or ha.endswith("." + hb) or hb.endswith("." + ha) or \
        ha.split(".")[-2:] == hb.split(".")[-2:]


class _Nothing:
    def __enter__(self):
        return None

    def __exit__(self, *a):
        return False


def capture(page, url):
    resp = page.goto(url, wait_until="domcontentloaded", timeout=35000)
    try:
        page.wait_for_load_state("networkidle", timeout=5000)
    except Exception:
        pass
    page.wait_for_timeout(800)
    status = resp.status if resp else 0
    final = page.url
    title = page.title() or ""
    try:
        body = page.locator("body").inner_text(timeout=4000)
    except Exception:
        body = ""
    if status >= 400:
        raise ValueError(f"HTTP {status}")
    if not same_site(url, final):
        raise ValueError(f"Redirected off-site to {host(final)}")
    if CHALLENGE.search(title) or CHALLENGE.search(body[:400]):
        raise ValueError("Login, bot check or error page")
    if looks_hijacked(url, title, body):
        raise ValueError("Domain looks parked, for sale, unfinished or taken over by an unrelated site")
    if len(body.strip()) < 60:
        raise ValueError("Page shows almost no content")
    # GitHub: close cookie/sign-in banners so the file or README is visible.
    if host(url) == "github.com":
        for sel in ["button:has-text('Dismiss')", "[aria-label='Close']"]:
            try:
                page.locator(sel).first.click(timeout=800)
            except Exception:
                pass
    png = page.screenshot(animations="disabled", timeout=15000)
    im = Image.open(io.BytesIO(png)).convert("RGB")
    if sum(ImageStat.Stat(im.resize((64, 40))).stddev) / 3 < 8:
        raise ValueError("Screenshot is mostly blank")
    im.thumbnail((800, 500))
    return im, status, final, title


def contact_sheet(items, dest):
    if not items:
        return
    cols, w, h = 6, 260, 162
    rows = (len(items) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * (h + 18)), "white")
    d = ImageDraw.Draw(sheet)
    for n, (label, path) in enumerate(items):
        x, y = (n % cols) * w, (n // cols) * (h + 18)
        with Image.open(path) as im:
            sheet.paste(im.convert("RGB").resize((w - 4, h - 4)), (x + 2, y + 2))
        d.text((x + 3, y + h), label[:42], fill="black")
    sheet.save(dest, quality=70)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    retry = "--retry" in sys.argv
    limit = int(next((a.split("=")[1] for a in sys.argv if a.startswith("--limit=")), "100000"))
    shard = next((a.split("=")[1] for a in sys.argv if a.startswith("--shard=")), None)  # "k/n": capture only, no catalog edits
    merge = "--merge" in sys.argv  # fold shard reports into the catalog
    lib_path = ROOT / "deep-library.json"
    rows = json.loads(lib_path.read_text(encoding="utf-8"))
    for cat in args:
        cs = slug(cat)
        img_dir = ROOT / "assets" / "previews" / cs
        img_dir.mkdir(parents=True, exist_ok=True)
        rep_dir = ROOT / "content" / "previews"
        rep_dir.mkdir(parents=True, exist_ok=True)
        rep_path = rep_dir / f"{cs}.json"
        report = {r["u"]: r for r in json.loads(rep_path.read_text())} if rep_path.exists() else {}
        if merge:
            for f in sorted(rep_dir.glob(f"{cs}.shard-*.json")):
                for e in json.loads(f.read_text()):
                    report[e["u"]] = e
                f.unlink()
            by_u = {r["u"]: r for r in rows}
            for e in report.values():
                if e["status"] == "captured" and e["u"] in by_u and (ROOT / e["image"]).is_file():
                    by_u[e["u"]]["i"] = e["image"]
            todo = []
        else:
            todo = None
        if todo is None:
            todo = [r for r in rows if r["c"] == cat and not r.get("i")
                    and (report.get(r["u"], {}).get("status") != "failed"
                         or (retry and TEMPORARY.search(report[r["u"]].get("reason", ""))))][:limit]
            if shard:
                k, n = map(int, shard.split("/"))
                todo = todo[k::n]
        print(f"{cat}: {len(todo)} to capture")
        hashes = {}
        with (sync_playwright() if todo else _Nothing()) as pw:
            browser = ctx = None

            def fresh():
                # (Re)start the browser; a heavy page can crash it, so recover instead of stopping.
                nonlocal_state["n"] = 0
                for x in (nonlocal_state.get("ctx"), nonlocal_state.get("browser")):
                    try:
                        x and x.close()
                    except Exception:
                        pass
                b = pw.chromium.launch(args=["--disable-dev-shm-usage"])
                c = b.new_context(viewport={"width": 1280, "height": 800}, device_scale_factor=1,
                                  locale="en-US", accept_downloads=False,
                                  user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                                             "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
                nonlocal_state.update(browser=b, ctx=c)
                return b, c

            nonlocal_state = {}
            if todo:
                browser, ctx = fresh()
            for n, r in enumerate(todo, 1):
                u = r["u"]
                nonlocal_state["n"] = nonlocal_state.get("n", 0) + 1
                if nonlocal_state["n"] > 40:  # fresh browser every 40 pages keeps memory in check
                    browser, ctx = fresh()
                try:
                    page = ctx.new_page()
                except Exception:
                    browser, ctx = fresh()
                    page = ctx.new_page()
                entry = {"u": u, "n": r["n"], "checked": time.strftime("%Y-%m-%d")}
                try:
                    im, status, final, title = capture(page, u)
                    buf = io.BytesIO()
                    im.save(buf, "WEBP", quality=72, method=6)
                    data = buf.getvalue()
                    digest = hashlib.sha1(data).hexdigest()
                    if digest in hashes:
                        raise ValueError(f"Identical image to {hashes[digest]}")
                    hashes[digest] = u
                    name = hashlib.sha1(u.encode()).hexdigest()[:12] + ".webp"
                    (img_dir / name).write_bytes(data)
                    if not shard:
                        r["i"] = f"assets/previews/{cs}/{name}"
                    entry.update(status="captured", image=f"assets/previews/{cs}/{name}", http=status, final=final, title=title[:120])
                except Exception as e:
                    entry.update(status="failed", reason=str(e).splitlines()[0][:200])
                finally:
                    try:
                        page.close()
                    except Exception:
                        browser, ctx = fresh()
                report[u] = entry
                print(f"[{n}/{len(todo)}] {entry['status']:8} {u[:90]} {entry.get('reason', '')}")
                time.sleep(0.5)
            if nonlocal_state.get("browser"):
                try:
                    nonlocal_state["browser"].close()
                except Exception:
                    pass
        if shard:
            done = [report[r["u"]] for r in todo]
            (rep_dir / f"{cs}.shard-{shard.split('/')[0]}.json").write_text(json.dumps(done, indent=1, ensure_ascii=False), encoding="utf-8")
            print(f"shard {shard}: {sum(e['status'] == 'captured' for e in done)}/{len(done)} captured")
            continue
        rep_path.write_text(json.dumps(list(report.values()), indent=1, ensure_ascii=False), encoding="utf-8")
        lib_path.write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
        got = [(r["n"], ROOT / r["i"]) for r in rows if r["c"] == cat and r.get("i", "").startswith("assets/previews/")]
        for old in rep_dir.glob(f"{cs}-sheet-*.jpg"):
            old.unlink()
        for k in range(0, len(got), 48):
            contact_sheet(got[k:k + 48], rep_dir / f"{cs}-sheet-{k // 48 + 1}.jpg")
        ok = sum(1 for v in report.values() if v["status"] == "captured")
        print(f"{cat}: {ok} captured, {len(report) - ok} failed")


if __name__ == "__main__":
    main()

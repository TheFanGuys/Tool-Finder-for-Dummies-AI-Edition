"""Apply hand-written plain-English cards to deep-library.json.

Cards live in content/cards/*.json as a list of objects keyed by url:
  {"u": url, "keep": true, "n": "Better name", "c": "New category",
   "d": "What it is", "e": "What you could do with it", "h": "1. ... 2. ... 3. ...",
   "why": "reason (only when keep is false)"}
Only fields present are changed. keep=false removes the entry (logged to content/cards/removed.jsonl).
Fails loudly on unknown urls, missing text or leftover template wording.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDS = ROOT / "content" / "cards"
TEMPLATE = re.compile(r"find its installation or connection guide|read its example and permissions|"
                      r"check its current features and access terms|find the demo or setup guide|"
                      r"read the README or documentation\. 2\. Follow the smallest example", re.I)


def main():
    lib_path = ROOT / "deep-library.json"
    rows = json.loads(lib_path.read_text(encoding="utf-8"))
    by_url = {r["u"]: r for r in rows}
    removed, changed, problems = [], 0, []
    log = CARDS / "removed.jsonl"
    already_removed = {json.loads(x)["u"] for x in log.read_text().splitlines()} if log.exists() else set()
    for f in sorted(CARDS.glob("*.json")):
        for card in json.loads(f.read_text(encoding="utf-8")):
            u = card["u"]
            if u not in by_url:
                if u in already_removed or u in {x["u"] for x in removed}:
                    continue
                problems.append(f"{f.name}: unknown url {u}")
                continue
            if card.get("keep") is False:
                if not card.get("why"):
                    problems.append(f"{f.name}: removal without reason {u}")
                    continue
                r = by_url.pop(u)
                removed.append({"u": u, "n": r.get("n"), "c": r.get("c"), "why": card["why"], "file": f.name})
                continue
            for k in ("d", "e", "h"):
                if not (card.get(k) or "").strip():
                    problems.append(f"{f.name}: missing {k} for {u}")
            if TEMPLATE.search(card.get("h", "")):
                problems.append(f"{f.name}: template steps for {u}")
            r = by_url[u]
            for k in ("n", "c", "s", "d", "e", "h"):
                if card.get(k):
                    r[k] = card[k]
            r["r"] = card.get("reviewed", str(date.today()))
            changed += 1
    if problems:
        print("\n".join(problems[:50]))
        sys.exit(f"{len(problems)} problems; nothing written")
    kept = [r for r in rows if r["u"] in by_url]
    lib_path.write_text(json.dumps(kept, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    old = already_removed
    with log.open("a", encoding="utf-8") as fh:
        for x in removed:
            if x["u"] not in old:
                fh.write(json.dumps(x, ensure_ascii=False) + "\n")
    print(f"Applied {changed} cards, removed {len(removed)}; catalog now {len(kept)} entries")


if __name__ == "__main__":
    main()

"""Find catalog links whose page looks parked, for sale, unfinished or taken over (e.g. by gambling sites).

Checks screenshot reports (page titles) and collected page text. Removes the screenshot from those cards
so a junk image is never shown, and lists them in content/previews/hijacked.json for removal in the card pass.
  python scripts/ai/flag_hijacked.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from capture_previews import looks_hijacked  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
lib = ROOT / "deep-library.json"
rows = json.loads(lib.read_text(encoding="utf-8"))
by_u = {r["u"]: r for r in rows}
found = {}
for f in (ROOT / "content" / "previews").glob("*.json"):
    if f.name == "hijacked.json":
        continue
    for e in json.loads(f.read_text(encoding="utf-8")):
        if e.get("status") == "captured" and looks_hijacked(e["u"], e.get("title", ""), ""):
            found[e["u"]] = {"u": e["u"], "n": e.get("n"), "title": e.get("title", ""), "from": "screenshot"}
for f in (ROOT / "content" / "sources").glob("*.jsonl"):
    for line in f.read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        if e.get("status") == 200 and looks_hijacked(e["u"], e.get("title", ""), (e.get("desc", "") + " " + e.get("text", ""))):
            found.setdefault(e["u"], {"u": e["u"], "n": by_u.get(e["u"], {}).get("n"), "title": e.get("title", ""), "from": "page text"})
stripped = 0
for u in found:
    r = by_u.get(u)
    if r and str(r.get("i", "")).startswith("assets/previews/"):
        img = ROOT / r.pop("i")
        img.unlink(missing_ok=True)
        stripped += 1
lib.write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
(ROOT / "content" / "previews" / "hijacked.json").write_text(json.dumps(sorted(found.values(), key=lambda x: x["u"]), indent=1, ensure_ascii=False), encoding="utf-8")
print(f"{len(found)} suspicious links; removed {stripped} screenshots")

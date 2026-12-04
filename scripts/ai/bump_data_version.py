"""Point the pages at the current deep-library.json so browsers don't show a stale cached copy.
Sets ?v=<short hash of the file> on every fetch of deep-library.json in classic.html and deep-library.html."""
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
v = hashlib.sha1((ROOT / "deep-library.json").read_bytes()).hexdigest()[:10]
for page in ("classic.html", "deep-library.html"):
    p = ROOT / page
    s = p.read_text(encoding="utf-8")
    new = re.sub(r"(\./deep-library\.json)(\?v=[\w.-]*)?(['\"])", rf"\1?v={v}\3", s)
    if new != s:
        p.write_text(new, encoding="utf-8")
        print(f"{page}: deep-library.json?v={v}")

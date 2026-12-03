# Plain-English card rewrite

Cards are written by hand (no AI API key), one category at a time, from the real page text.

1. List categories in `content/sources/REQUEST.txt` and push. The "Collect page text" workflow saves each link's
   page text to `content/sources/<category>.jsonl`.
2. Snapshot the catalog (`cp deep-library.json /tmp/dl-snapshot.json`), then read entries with
   `python scripts/ai/view_sources.py "<Category>" <source-file-stem> <from> <to> <chars>`.
3. Write cards in `content/cards/src/<name>.py` as `CARDS = {index: {...}}` (indexes refer to the snapshot).
   Use `x=1, why=...` to remove a junk link.
4. `python scripts/ai/make_cards.py "<Category>" content/cards/src/<name>.py content/cards/<name>.json /tmp/dl-snapshot.json`
5. `python scripts/ai/apply_cards.py` applies every card file to `deep-library.json` (safe to re-run).
   Removed links and reasons are logged in `content/cards/removed.jsonl`.

## Progress
| Category | Links | Status |
| --- | ---: | --- |
| Prompts & instructions | 306 | Done: 299 rewritten (3 moved to better categories), 7 removed; 294 real screenshots |
| AI tools & LLM apps | 1,523 | Cards 1–204 written; ~1,200 screenshots |
| Everything else | ~8,150 | Not started |

## Screenshots
List categories in `content/previews/REQUEST.txt` and push. The "Capture real page screenshots" workflow opens each
link in a real browser, saves a WebP to `assets/previews/<category>/`, sets the card's `i` field, and logs every
outcome in `content/previews/<category>.json` with contact sheets for review. Run it again with "retry" to retry failures.

## Screenshot status (Dec 3, 2026)
9,400+ of 9,941 cards have a real screenshot. Parked, for-sale, gambling, shut-down and login-only pages are filtered out (`flag_hijacked.py`).

# Tool Finder for Dummies AI Edition — continuation plan

Updated December 3, 2026 (Arizona). Repository: TheFanGuys/Tool-Finder-for-Dummies-AI-Edition. Live: https://thefanguys.github.io/Tool-Finder-for-Dummies-AI-Edition/

## December 4, 2026 — new home page is live
The goal-first site (Kyoto dusk) replaced the home page. The old catalog page is now `classic.html`; every script and workflow that edited `index.html` now edits `classic.html`. `/v2/` only redirects. Goals and lessons live in `data.js`. Image file names are in `img/README.md`.

## Start here in a new chat

Read the current branch, this file, and the category audits. Continue in the site's category order. The user's standing instruction is to finish **every link in each category**, publish it, and check the live result before moving on. Do not mark a category complete because a script ran or because images merely exist.

## Definition of completion for every link

1. Open the real destination and confirm it is the intended official product, source project, README, demo, dataset, or guide. Check redirect, duplication, and AI relevance. Remove unrelated code links and place useful links in their actual function category.
2. Write an accurate, distinct explanation in everyday language, a practical use case, and specific beginner actions. Say when a link is code, a downloadable app, an online service, a dataset, or a resource list. Do not use recycled boilerplate.
3. Capture a genuine screenshot of that link's landing page, application, README, terminal demonstration, or original source. Each card needs its own recognizably different image. **Do not create generic generated or simulated artwork as a stand-in.** Record the capture URL and inspect a contact sheet for blank pages, access challenges, redirects, and wrong sites. If the source is truly inaccessible, mark the preview unavailable and the reason; never label a placeholder a real screenshot.
4. Confirm that the Visit website link, image, text, and category render on GitHub Pages, including the full category after “Show more.” A transient 403 is inconclusive. Check with a different authorized reader when practical, within the user's 50-credit cap for connected page reads.
5. Update a machine-readable capture audit, exact counts, and unresolved exceptions. Only call a category complete if all retained cards pass or a specific source-owned outage is plainly marked and cannot be resolved.

## Current status

- Discover: 19 curated AI discovery sources, 19 actual landing/README screenshots; 24 other products moved to functional categories, 13 weak or irrelevant lists removed. Audit: `audit/discover-category.md`, `audit/discover-captures.json`.
- Research: 36 retained sources with individual descriptions, use cases, and first steps; 35 authentic captures. Project Gutenberg returned its own 503 maintenance page and has a visible unavailable status. Audit: `audit/research-category.md`, `audit/research-captures.json`.
- Design: 44 retained cards and 44 genuine source screenshots. Krea's video page moved to Video & audio; three generic UI code frameworks removed. Three blank/error captures were replaced with the original sites' real pages. Audit: `audit/design-category.md`, `audit/design-captures.json`.
- Video & audio: 64 retained cards with actual source-page or README captures. Grok and Wispr Flow moved to functional categories, discontinued Sora removed, legacy Piper and LTX links changed to their active repositories, and blank captures replaced. Audit: `audit/video-category.md`, `audit/video-captures.json`. Live category filter checked after publishing: 64 cards, 64 distinct image URLs, and no simulated labels. Lazy-loaded images appear as the user scrolls. The DaVinci Resolve site capture contains a black embedded video frame and may merit a better official page section.
- Build: 22 retained cards with 22 distinct real source screenshots; 69 entries moved to their functional categories and 30 generic or retired entries removed. Lovable, Replit, and Codex captures were recovered with a second reader. The live Build filter showed 22 cards, 22 unique images, zero simulated labels, and no broken loaded images. Audits: `audit/build-category.md`, `audit/build-captures.json`. Moved entries remain unfinished until their destination category is reviewed.\n- Motion: 12 retained cards with 12 actual source screenshots (11 linked GitHub README/repository pages and PixiJS official project site); capture URLs and outcomes in `audit/motion-captures.json`. The page delivered 12 distinct images after publishing. Screenshots are genuine source pages; some are text-heavy documentation views.
- Data: 34 retained cards reviewed; 31 genuine source captures, including four explicitly labeled related pages from the same source organization. UN DESA, IOM, and USGS remain source-restricted with visible unavailable previews. Live filter showed all 34 after Show more; all 31 captured image URLs responded. Audit: `audit/data-category.md`, `audit/data-captures.json`.
- Present: 16 cards, 15 real source captures (five marked as related official pages) and one plainly unavailable Canva Whiteboards preview due to an automated access challenge. Live filter and all 15 image URLs checked. Audit: `audit/present-category.md`, `audit/present-captures.json`.
- Local AI: 14 cards (13 tools plus one guide), 13 real source captures and one plainly unavailable guide preview obscured by sign-in. Live filter showed all 14 and all 13 image URLs responded. Audit: `audit/local-ai-category.md`, `audit/local-ai-captures.json`.
- Agent skills: **not complete**. After source audits and removal of broken paths and 17 exact duplicate skill files, 1,173 imported cards remain. At the latest documented editorial checkpoint, 690 have individual examples and starting steps, while 483 still use a template. Two previews are marked unavailable. All 19 featured skills have actual source-page captures, but their prose needs review. The live category includes additional core entries. See `audit/agent-skills-category.md`; continue with position 700 after checking current data.
- Remaining main and imported categories: **not complete**. `deep-library.json` has more than 10,000 imported rows, most without reviewed images. Previous category art or template images do not establish per-link completion. Continue the Agent skills editorial review from imported position 700, or the first remaining generic entry if the catalog has changed. Then continue in page order: Claude Code, MCP servers, Prompts, AI agents, AI tools, Self-hosted, JavaScript, Python, Dev tools, No-code, etc.

## Repository and publish notes

The core cards live inside the `resource-data` JSON script in `index.html`; imported cards live in `deep-library.json`. Capture scripts and category audits live in `scripts/` and `audit/`. The local checkout may have uncommitted prior work; fetch and inspect `origin/main` before edits.

For a large HTML or JSON file, do not send base64 through a capped tool result: a prior attempt silently truncated `index.html` and broke Pages. Publish a small script/workflow through the GitHub connector to edit and commit on the runner, or use verified authenticated git. Parse the remote JSON and open a fresh live Pages URL with a cache-busting query after deployment. A push alone is not verification.

The user previously allowed up to 50 connected-reader credits for this work. Track usage and do not exceed that cap. GitHub Actions headless captures do not use those credits. If a page remains inaccessible, state the exact exception and keep working on other cards without a fake image.

December 2 checkpoint: batches `0125-0149`, `0150-0174`, and `0175-0199` are published. Two source-range entries were duplicates removed earlier. The SwiftUI skill link was corrected to its current file; its GitHub-rendered page had an intermittent 503, so the live badge remains unverified. Continue from 300 and do not mark Agent skills complete.

Later December 2 checkpoint: positions 200–299 published with source-guided examples and steps. The live card renderer no longer appends stock source prose to edited entries. Repository count is 293 edited, 880 template. Continue with position 300; category still unfinished.

Latest December 2 checkpoint: positions 300–399 published in four editorial audits. Imported Agent skills: 1,173 total, 393 individualized, 780 template. Continue at position 400. The category and the overall catalog are unfinished.

Next December 2 checkpoint: positions 400–449 published. Imported Agent skills: 1,173 total, 443 individualized, 730 template. Continue at position 450. No category completion claim.

December 2 continuation: positions 450–649 published. Exact imported Agent skills count: 1,173; 640 individualized use cases and steps; 533 template. Continue at 650. This category and the overall catalog remain unfinished.

## 2026-12-02 checkpoint through position 699

The Agent skills source-guided editorial pass reached positions 650–699. All 50 entries received distinct practical examples and first steps. ToolUniverse's repository and skills directory were checked through GitHub after a transient 404 in the source audit; it remains in the catalog. Repository JSON has 1,173 Agent skills entries, 690 with individualized examples/steps and 483 still carrying template guidance. Next batch starts at position 700. This is an editorial checkpoint, not category completion: official link checks, screenshots, descriptions, and rendered site review remain required across the category.

## AI Education — separate future workstream

The user wants a dedicated AI Education section inside Tool Finder: a plain-language path to learn AI, a keyword glossary linked from lessons, educational sources the user will add, and cross-links to relevant catalog categories and cards. The detailed product requirements and completion standard are in `AI-EDUCATION-PLAN.md`.

**Kickoff trigger:** When the user tells a new chat to work on the “Tool Finder AI Education section,” read that plan and start by asking its five numbered questions together. Use the answers to set the curriculum and page structure before implementation. This education workstream is planned; it is not yet built and does not mark any existing category complete. Continue the separate catalog editorial pass from Agent skills position 700 unless the user directs a different priority.

## Theme and education review checkpoint — December 2, 2026

A reviewable Kyoto dusk palette change is prepared for `index.html`, `deep-library.html`, `catalog-auditor.html`, and the new `education.html`. Colors come from the owner-provided image. The education page has 12 lessons, three learning paths, 30 glossary terms and links to catalog categories. The change should be reviewed on iPhone Safari and published only after explicit approval; do not mark the education workstream or catalog categories complete based on a local syntax pass.


## Mandatory completion validation
Before claiming any category complete, follow [COMPLETION-HANDOFF.md](COMPLETION-HANDOFF.md). Run the validator against current inventory, inspect category findings and individual evidence, and never equate automated checks with editorial approval. See the Catalog completion validator workflow for reports.

## December 3 — zero-Firecrawl screenshot engine handoff (latest)
The engine is on branch `screenshot-engine-test`, NOT merged into main. Owner authorized development and testing, not publication of the engine. Do not merge it without explicit approval. No Firecrawl credits were consumed; credits renew December 9.
- Engine: `scripts/capture_catalog.py`; dependencies: `scripts/requirements-capture.txt`; tests: `scripts/test_capture_catalog.py`; staged validator adapter: `scripts/validate_capture_stage.py`; workflow: `.github/workflows/screenshot-engine-test.yml` (all on test branch).
- Successful live smoke run 47126749180 captured four genuine public source pages and resumed with zero new attempts. Expanded smoke run 47129870670 passed imported catalog, verified-image preservation and staged validator tests. Download artifacts from the Actions run pages. Individual visual inspection is still pending.
- Latest real-catalog pilot run 47130284237 was in progress at handoff. Check its conclusion and screenshot-pilot-results artifact; 12 attempts across Learning and Design, not a category completion claim. Inspect every image and exception. Explicit raster replacement lists and SVG replacement are opt-in; preserve existing verified images. Staging is outside checkout. No automatic publication or editorial approval. Expanded archive support is optional; do not reintroduce removed non-AI resources.
- Remaining engine work: verify latest pilot and raster replacement protection, inspect screenshots, confirm duplicate handling and validator results against actual inventory, prepare merge for owner approval. Current engine does not automatically apply staged proposals to published catalog. Keep editorial work moving independently using existing approved methods.
- Agent skills: latest documented checkpoint 1,173 imported, 690 individualized, 483 template. Start at position 700 or first actual unedited entry after fetching current main; reconcile counts, source exceptions and all review evidence. Do not treat these historical counts as fresh inventory. Continue categories in order, completing every retained AI-relevant link with unique genuine screenshot or explicit exception, accurate plain-language description, use case, actionable steps, destination and live rendering checks. Run completion validator and inspect affected entries. No generic images, no boilerplate, no false completion.
- Work continuously within available execution time; do not ask for approval at routine checkpoints. If blocked, record exact remaining work and continue independent tasks. Do not claim background execution unless actually scheduled.

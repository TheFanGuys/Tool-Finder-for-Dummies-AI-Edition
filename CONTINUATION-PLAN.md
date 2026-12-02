# Tool Finder continuation plan

Updated December 1, 2026. Repository: `TheFanGuys/Tool-Finder-for-Dummies-AI-Edition`. Live site: https://thefanguys.github.io/Tool-Finder-for-Dummies-AI-Edition/

## Copy this into a new chat

> Continue my Tool Finder for Dummies AI Edition project at `TheFanGuys/Tool-Finder-for-Dummies-AI-Edition`. Read `CONTINUATION-PLAN.md`, `audit/maps-category.md`, `audit/learning-category.md`, and the latest repository state first. Work through **one main category at a time**: inspect every entry and destination, remove duplicates and irrelevant links, correct categories and subcategories, write accurate plain-English descriptions and specific beginner steps, create a distinct detailed **simulated example image** for every resource, publish the changes to GitHub Pages, verify the live result, and report exact counts and unresolved checks. Use the Discover tool cards as the visual benchmark. Do the work yourself; do not send me a review queue or ask me to find links or images. The broad spreadsheet export has been removed from the AI Edition. Resume with the large retained AI categories, starting with MCP servers, AI tools & LLM apps, and Agent skills. The generated card art and starting steps are provisional until each entry is individually reviewed.

## Nonnegotiable image standard

Every **individual tool or resource card** needs its own image. The image should simulate a plausible result made with the tool, or a realistic view of the kind of workspace the resource provides. For a video editor, show an edited clip and timeline; for map data, show a map made from that data; for a code library, show a small project using it; for a course, show a lesson and exercise. Vary subject matter, composition, and content by entry. The image should teach a newcomer what the tool is for at a glance.

Discover's detailed miniature project screens are the reference. Avoid generic icons, repeated abstract backgrounds, simple colored boxes, logo-only cards, and one template with only the name changed. Make the card readable at phone width. Label simulated scenes as examples so nobody mistakes them for actual product screenshots. Do not claim that the product produced the image. If a true product screenshot is used instead, verify rights and identify it honestly. Keep the original image file in `assets/` and the card's path in the record; check it loads on the live site. Category menu art also needs meaningful, distinct project imagery, though the per-entry images take priority.

## Entry acceptance checklist

1. The URL resolves to the intended official product, project, package, or original source. Check redirects, 404s, changed names, and duplicates. A 403 or timeout is **inconclusive**; verify another way or report it.
2. The main category and subcategory describe what the resource actually does. Remove share buttons, advertisements, and unrelated rows accidentally imported as resources.
3. Describe it in everyday language. Say whether it is a ready-to-use website, a downloadable app, code to install, a dataset, a guide, or a directory. Explain unfamiliar terms briefly.
4. Give a concrete first project and tool-specific steps that a newcomer can follow. Include setup/account/API-key requirements when relevant. Do not recycle generic instructions.
5. Supply a distinct, detailed simulated project or workspace image as defined above. Check the file and rendered card. If a real site uses the tool and the connection can be verified, add its link; never invent one.
6. Update a category audit with reviewed count, corrections, link results, examples and limitations. Publish; inspect the category menu, subcategories, cards, images, and Visit website links on the live GitHub Pages site.

## Current progress and corrections

| Area | State | Next action |
| --- | --- | --- |
| Discover | Visual benchmark: detailed sample project screens | Audit its links and text when its turn comes. |
| Maps & GeoJSON | 118 retained entries after removing the unrelated Stopwatch Transit timetable; source and visual review remains in progress. See `audit/maps-category.md` and `audit/map-card-review.md`. | Three cards were individually corrected in this pass (Fiona, Historical Basemaps, Zagreb 3D); the other images and claims require individual source-to-art checks. Do not mark complete based on unique image paths alone. |
| Learning | Three main entries have revised text, steps, and detailed PNG example screens. See `audit/learning-category.md`. | Maintain and recheck links when needed. |
| Motion | 12 official repository URLs and descriptions reviewed; 12 individually written steps and detailed simulated project screens. See `audit/motion-category.md`. | Confirm live deployment and continue with another main category. |
| Data | 31 featured entries reviewed, six subcategories and 31 project images. See `audit/data-category.md`. | Maintain and recheck links when needed. |
| Present | 16 featured entries reviewed, four subcategories, 16 individual project images; see `audit/present-category.md`. | Confirm live deployment, then continue with Local AI. |
| Local AI | 15 records reviewed and two duplicate tool cards removed; 13 unique entries, four subcategories and simulated project images. See `audit/local-ai-category.md`. | Confirm live deployment, then continue category by category. |
| Imported AI catalog | Narrowed from 21,294 to 10,222 unique described entries; all have a first-use field and dynamic simulated examples on the main site. HTTP checks in `audit/live-shard-*.json` cover most, but 164 broken results are hidden and many tool claims have not been individually verified. See `audit/ai-scope-cleanup.md`. | Review each large category for actual features, precise steps, intended URL, category and distinct project art. MCP servers (5,428 imported after three obsolete listings and one duplicate were removed) received provisional named setup steps; 29 official-provider entries now have individually reviewed text and distinct project art. See the three `audit/mcp-official-batch*.md` reports. The others are provisional. |
| Expanded library | Removed the separate 99,661-link general software/hardware export and its public pages. | Restore individual AI-relevant entries from git history only after reviewing them. |
| Other featured categories | Not individually completed. | Review supporting tools for a direct AI workflow; remove unrelated code and lists. |

The older simple Maps SVGs remain in the repository as unused historical assets; the catalog should point to `assets/map-screens/` after the publication workflow completes. The old site review queue is an internal inventory, not a task for the user.

## Repository map and safe publishing

- `index.html`: featured records in `<script id="resource-data">`, main menus, subcategory rules, card rendering.
- `deep-library.json`: imported catalog, including the retained Maps rows. Keys include `n` name, `u` URL, `d` description, `c` main category, `s` subcategory, `h` first step, `p` context, `i` image.
- The broad `expanded-data/` export and topic pages were removed from `main`; old versions remain in git history.
- `assets/learning-projects/*.png`: three detailed Learning sample screens.
- `assets/map-screens/*.svg`: detailed simulated Maps project screens; `audit/map-image-manifest.json` maps URL to file.
- `audit/summary.json`, `audit/catalog-audit.csv.gz`, `audit/maps-live.json`: machine inventory and checks. HTTP response alone never proves usability.

**Large-file warning:** On December 1 an upload of `deep-library.json` through a base64 tool response was silently truncated to 786,446 bytes; it was restored from the intact prior Git blob in commit `bb2d92d`. Never transport that 5 MB file through a capped shell/tool output. Edit it in a local worktree and publish via authenticated Git, a small GitHub Actions script that modifies and commits it in the runner, or verified chunk-safe upload. After publishing, compare byte sizes and parse the remote JSON, then confirm imported category counts on the live site. Do not run `scripts/curate_learning.py` again merely for cleanup: it rewrites the three PNG paths and regenerates older SVG artwork.

GitHub Pages can lag behind `main`. Confirm the deployed site uses the new image URLs and the images load before reporting them as published. A local file or pushed commit alone is not the final check.

## Next sequence

1. Verify GitHub Pages serves the AI-scoped catalog and the generated example images load on a phone.
2. Review the remaining 5,428 imported MCP servers in batches, correcting broken or redirected URLs, descriptions, exact setup steps, subcategories, and individual project examples. Do not count generated template art as completed bespoke art.
3. Continue with AI tools & LLM apps (1,490 visible) and Agent skills (1,404 visible), then the smaller retained categories and featured records. Publish each reviewed batch; update category audits and this document with exact remaining counts.

- December 1, 2026: Second official MCP batch reviewed 11 more provider entries (Box through Dash0), for 19 bespoke official-provider example images total. Updated Box and Dart from older local/community setup to hosted provider guidance, Convex to its current official developer guide, and recorded provider-page reviews in `audit/mcp-official-checked.json`. MCP remains 5,430 imported rows, 5,325 visible after existing broken-link filters. The other entries remain provisional until individually reviewed. See `audit/mcp-official-batch-2.md`.

- December 1, 2026: Third official MCP batch reviewed ten more provider cards, removed the defunct FetchSERP repository entry, and merged a duplicate Firecrawl repository row. There are now 29 bespoke official-provider card images and 5,428 imported MCP rows. The remaining entries are provisional. See `audit/mcp-official-batch-3.md`.

- December 1, 2026: Replaced the generic ElevenLabs AI voice card with a distinct illustrated Arizona night-sky narration project. Corrected the core product URL and beginner instructions. Removed the imported Eleven Labs duplicate and obsolete Eleven Labs Beta article; the separate hosted ElevenLabs MCP connector remains in MCP servers. See `audit/elevenlabs-image-fix.md`.

- December 1, 2026: Resumed Maps image QA. Removed the miscategorized Stopwatch Transit entry after its URL redirected to a timetable site; corrected Fiona, Historical Basemaps, and Zagreb 3D imagery and text. The live Maps category has 118 entries. Visual review of the remaining cards and the broader catalog is incomplete; see `audit/map-card-review.md`.

# Tool Finder continuation plan

Updated December 1, 2026. Repository: `TheFanGuys/Tool-Finder-for-Dummies-AI-Edition`. Live site: https://thefanguys.github.io/Tool-Finder-for-Dummies-AI-Edition/

## Copy this into a new chat

> Continue my Tool Finder for Dummies AI Edition project at `TheFanGuys/Tool-Finder-for-Dummies-AI-Edition`. Read `CONTINUATION-PLAN.md`, `audit/maps-category.md`, `audit/learning-category.md`, and the latest repository state first. Work through **one main category at a time**: inspect every entry and destination, remove duplicates and irrelevant links, correct categories and subcategories, write accurate plain-English descriptions and specific beginner steps, create a distinct detailed **simulated example image** for every resource, publish the changes to GitHub Pages, verify the live result, and report exact counts and unresolved checks. Use the Discover tool cards as the visual benchmark. Do the work yourself; do not send me a review queue or ask me to find links or images. Confirm the published Maps & GeoJSON image upgrade, then continue with the next category.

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
| Maps & GeoJSON | 119 entries; eight subcategories; individually written steps; 114 URL checks responded, five npm checks inconclusive. See `audit/maps-category.md`. | 119 detailed simulated map-workspace screens are published; five blocked npm listings were replaced with responding project sources. Confirm the latest deployment and continue routine maintenance. |
| Learning | Three main entries (YouLearn, Awesome LLM Apps, Prompt Engineering Tutorials) have revised text, steps, and detailed PNG example screens. See `audit/learning-category.md`. | Confirm the stray imported Mastodon sharing URL is removed by the cleanup workflow. The separate expanded `Learn`, `Books`, `Theory`, and `Computer Science` datasets are still unreviewed. |
| Motion | 12 official repository URLs and descriptions reviewed; 12 individually written steps and detailed simulated project screens. See `audit/motion-category.md`. | Confirm live deployment and continue with another main category. |
| Data | 31 featured entries reviewed, six subcategories, 31 project images, 25 HTTP responses and six inconclusive automated responses. See `audit/data-category.md`. | Confirm live deployment, then continue with Present. |
| Data | 31 featured entries reviewed, six subcategories, 31 project images, 25 HTTP responses and six inconclusive automated responses. See `audit/data-category.md`. | Confirm live deployment, then continue with Present. |
| Present | 16 featured entries reviewed, four subcategories, 16 individual project images; see `audit/present-category.md`. | Confirm live deployment, then continue with Local AI. |
| Local AI | 15 records reviewed and two duplicate tool cards removed; 13 unique entries, four subcategories and simulated project images. See `audit/local-ai-category.md`. | Confirm live deployment, then continue category by category. |
| Other main categories | Not individually completed. | Take one category at a time, publish and verify before reporting completion. |
| Expanded library | About 99,000 additional links under separate topic pages. | Treat as a distinct, much larger audit. Do not call those links reviewed because a similarly named main category was reviewed. |

The older simple Maps SVGs remain in the repository as unused historical assets; the catalog should point to `assets/map-screens/` after the publication workflow completes. The old site review queue is an internal inventory, not a task for the user.

## Repository map and safe publishing

- `index.html`: featured records in `<script id="resource-data">`, main menus, subcategory rules, card rendering.
- `deep-library.json`: imported catalog, including the 119 Maps rows. Keys include `n` name, `u` URL, `d` description, `c` main category, `s` subcategory, `h` first step, `p` context, `i` image.
- `expanded-data/` and `expanded-meta.json`: separate large library and topic pages.
- `assets/learning-projects/*.png`: three detailed Learning sample screens.
- `assets/map-screens/*.svg`: detailed simulated Maps project screens; `audit/map-image-manifest.json` maps URL to file.
- `audit/summary.json`, `audit/catalog-audit.csv.gz`, `audit/maps-live.json`: machine inventory and checks. HTTP response alone never proves usability.

**Large-file warning:** On December 1 an upload of `deep-library.json` through a base64 tool response was silently truncated to 786,446 bytes; it was restored from the intact prior Git blob in commit `bb2d92d`. Never transport that 5 MB file through a capped shell/tool output. Edit it in a local worktree and publish via authenticated Git, a small GitHub Actions script that modifies and commits it in the runner, or verified chunk-safe upload. After publishing, compare byte sizes and parse the remote JSON, then confirm imported category counts on the live site. Do not run `scripts/curate_learning.py` again merely for cleanup: it rewrites the three PNG paths and regenerates older SVG artwork.

GitHub Pages can lag behind `main`. Confirm the deployed site uses the new image URLs and the images load before reporting them as published. A local file or pushed commit alone is not the final check.

## Next sequence

1. Verify the cleanup of the stray Learning share URL and that the restored imported catalog loads.
2. Check the latest Maps deployment and the five replacement source links; keep the category audit current.
3. Work through the next main category after Local AI with all six acceptance checks, publish it, then proceed category by category. Keep this document and each category audit updated so any later chat can resume without guessing.

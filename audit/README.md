# Tool Finder catalog audit

The downloadable [row-by-row audit](catalog-audit.csv.gz) covers **all 121,392 catalog records**: 444 home catalog entries, 21,295 imported links, and 99,653 expanded-library links. Each row includes its URL, origin, main category, subcategory, description, first-step status, image status, historical link check, current HTTP result when available, and whether a real-world example site was verified. Regenerate it with `python scripts/audit_catalog.py`.

## Findings

| Check | Result |
| --- | ---: |
| Stored URLs with valid HTTP(S) syntax | 121,392 / 121,392 |
| Exact normalized URL duplicates | 0 |
| Entries with a short or missing description | 12,721 |
| Entries with reused or generic first steps | 121,232 |
| Entries with individually worded first steps (accuracy still unverified) | 160 |
| Entries with distinct, present local images | 563 total, including 119 map sample projects |
| Imported and expanded entries with generated illustrations instead of independently verified tool examples | 120,829 |
| Current check: responded | 110,521 |
| Current check: 404/410 | 2,798 |
| Current check: inconclusive | 8,073 |
| Main entries previously checked with a responding destination | 412 / 444 |
| Source-page descriptions added to thin entries | 7,176 |
| Main entries still pointing to a confirmed 404 after correction | 0 |
| Verified example galleries linked on featured cards | 2 |

An HTTP response shows that a destination responded at a point in time. It does not prove the resource is the intended one, is safe, has current features, or has an example site using it. HTTP 403, 429, bot challenges, timeouts, and unavailable networks are **unverified**, not broken. Historical checks are not current checks.

The broken Census migration link found among the 444 main entries was replaced with the Census Bureau's working [Migration/Geographic Mobility page](https://www.census.gov/topics/population/migration.html). The latest combined audit records 2,798 URLs returning 404/410 after a GET retry. Normal browsing withholds them; the audit retains each record for replacement review. Another 8,073 checks were inconclusive and remain visible. Fourteen URL variants of featured tools were removed from the imported collections.

## Changes made during this audit

- The expanded library now opens with **main categories**, followed by its original topic **subcategories**. The home catalog now provides subcategory menus for **all 25 main categories**.
- Imported and expanded resource cards now have a distinct local-generated illustration based on their name, purpose, and URL. These are explicitly labeled as illustrations; they are not screenshots or verified examples of the product.
- Descriptions for 7,176 short entries were populated from linked-page metadata with provenance. They still require editorial accuracy review.
- A reproducible inventory lists what still needs description, instruction, destination, visual, category, and real-world-example review for each link.
- Nine featured tools were moved to more fitting categories. D3 and Remotion now link to project galleries that show their use.

The [Maps & GeoJSON category pass](maps-category.md) documents its 119 entries, revised destinations, illustrations, and five npm responses that blocked automated checks.\n\n## Remaining review

The directory is too large to claim that every external destination and use case has been manually verified. The row-by-row report makes the outstanding work explicit. Start with `description_review=needs review`, `instruction_review=generic`, `current_http_check=not checked` or `unverified`, and `real_world_example=not supplied or verified`. For a tool used by another website, add that example only after confirming it actually uses the tool; a tool's own homepage is not such evidence.

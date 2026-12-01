# Data category audit — December 1, 2026

Reviewed all **31 featured Data entries** and their exact URLs. There were no duplicate URLs among them or exact duplicates in the imported main catalog. All remain in Data because the main category includes charts, datasets, diagrams, and geographic data; the narrower **Maps & GeoJSON** category is a separate imported collection of technical GeoJSON resources.

| Subcategory | Count | Examples |
| --- | ---: | --- |
| Chart builders | 6 | ECharts, Chart.js, D3, Observable Plot, Datawrapper, Flourish |
| Official data & research | 7 | UN DESA, UNHCR, World Bank, Census, DHS, IOM, Our World in Data |
| Maps & location | 11 | QGIS, OpenStreetMap, MapLibre, GeoJSON.io |
| Satellite imagery | 3 | NASA Earthdata, USGS EarthExplorer, Copernicus Browser |
| Data directories | 3 | Public APIs, Awesome Public Datasets, Awesome Jupyter AI |
| Diagrams | 1 | Mermaid |

Each card now names the kind of resource, gives a specific beginner project and instructions, notes account or coding requirements, and uses a separate SVG illustration of a plausible project. All 31 SVGs parse successfully. They are **fictional simulated examples**, not product screenshots or real data; text on each image says so. D3 retains its verified official example-gallery link. No unverified production-site examples were invented.

## Address results

Automated GET checks returned HTTP 200 for **25 of 31** addresses on December 1. Six returned a block or service error: UN DESA (403), UNHCR (429), IOM (403), DHS (403), Natural Earth (406), and USGS EarthExplorer (503). Search results from those organizations showed the official pages at the listed destinations, but the automated request did not establish that they load in every visitor's browser. These six remain **inconclusive**, not broken. The UN DESA and UNHCR URLs were normalized to the official indexed form; Observable Plot was updated to its current official documentation URL.

An HTTP response establishes that a page answered a request, not that the product can be installed, its data is current, or every action in the project example works. The separate expanded data-topic collection and the other main categories remain outside this category audit.

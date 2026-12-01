# Maps & GeoJSON category pass

This category now contains **119 resources** under eight subcategories: Map data (17), Editors & viewers (16), Converters (35), Map operations (26), Validators (8), Map services (7), Programming libraries (6), and Guides & standards (4).

Each entry has a beginner-oriented description, an individually written first step, and a distinct, detailed local simulated map-workspace image of a sample project. The 119 replacement screens include map canvases, contextual panels, validation results, and before/after views according to the task. Each has a different scenario or geographic setting. They are labeled simulated projects; they are not product screenshots or claims that a tool made the artwork. The published category menu and new image paths were checked on the live site; the complete catalog has 119 distinct local image files.

## Destination checks

All 119 current addresses have now been checked. The previous pass had 114 responding destinations and five npm package pages returning HTTP 403 to the automated checker. On December 1, 2026, the five packages were traced through official package metadata to their project sources. Four project sources and the documented `shp2json` command in the shapefile project responded with HTTP 200. Their cards now link to those readable source pages. The individual results are in [maps-live.json](maps-live.json). No destination remains labeled inconclusive in this category.

| Previous blocked package page | Published project source |
| --- | --- |
| geojson-extent | https://github.com/mapbox/geojson-extent |
| geojson-pick | https://github.com/node-geojson/geojson-pick |
| geojson-validation | https://gitlab.com/mjbecze/GeoJSON-Validation |
| geojson2ndjson | https://github.com/stevage/geojson2ndjson |
| shp2json | https://github.com/mbostock/shapefile (the documented `shp2json` command) |

- The missing `point-grouper` repository was retired. Turf already covers point-in-polygon work in this category.
- The missing `shp2json` repository link was replaced with its published npm package page.
- `mapstarter.com` was replaced with the project's source repository.
- The discontinued Mapzen Metro Extracts listing was replaced with Interline's current OSM Extracts portal.
- The version-pinned geobuf npm URL was replaced with the project's source repository.

An HTTP response is an availability check, not proof of functionality or maintenance. Independently verified sites using every library have not been established and are not invented in the entries. An HTTP response proves page availability, not that the software still runs correctly.

# Tool Finder for Dummies — AI Edition

A static website with no build step or server code. The root `index.html` is the home page. `expanded-library.html` contains the additional spreadsheet collection.

## Publish with GitHub Pages

1. Create or open your GitHub repository named **Tool Finder for Dummies AI Edition**. GitHub will usually use a URL-safe repository name such as `Tool-Finder-for-Dummies-AI-Edition`.
2. Extract this ZIP. Upload **the contents of the ZIP** to the repository root on the `main` branch. `index.html` must be at the root, not inside a `dist` or ZIP folder. Commit the upload.
3. In the repository, open **Settings → Pages → Build and deployment**. Choose **Deploy from a branch**, then `main` and `/ (root)`. Save.
4. Open the Pages URL shown in Settings after deployment. It will usually be `https://YOUR-USERNAME.github.io/REPOSITORY-NAME/`.

You can also test it locally with `python -m http.server 8000` from the extracted folder, then visit `http://localhost:8000/`. Opening `index.html` directly as a file may prevent JSON loading in some browsers.

## Files

- `index.html`: main finder, categories, guided answers, saved links, and personal additions.
- `deep-library.json`, `link-audit.json`, `original-link-audit.json`, `imported-preview-map.json`: main catalog data and link/image metadata.
- `expanded-library.html`, `expanded-data/`, `expanded-meta.json`, `expanded-prompts.json`: searchable resources and prompts from the supplied spreadsheet.
- `assets/`: illustrations, tool previews, and the local search library.

The site uses browser storage for saved links and personal additions. Those do **not** automatically follow you to a new domain or device. In the current site, use **Export my additions & saved list**; on the new GitHub Pages site, use **Import backup**.

External websites, optional screenshot previews, and downloads require internet. The catalog and finder themselves are static; the site does not run an AI model. Many imported descriptions came from curated lists and were not individually reviewed. Check a link's destination, license, and current requirements before using it.

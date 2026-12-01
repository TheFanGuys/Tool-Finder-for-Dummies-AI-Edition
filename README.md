# Tool Finder for Dummies — AI Edition

**A better way to find your next tool.** Tell the finder what you want to make or solve, then browse plain-English explanations, practical first steps, and visual examples. [Open the tool finder](https://thefanguys.github.io/Tool-Finder-for-Dummies-AI-Edition/).

You don't need to know whether your idea calls for a local AI model, an agent skill, a design app, or an API. Start with the goal. For example: *“I want an AI assistant that works offline”* or *“I need to make a short video.”* The finder suggests relevant starting points and lets you keep exploring.

## What you can do

- **Search by goal or keyword.** See suggestions alongside the full resource catalog.
- **Browse categories.** Move from broad topics to individual tools, projects, learning resources, and curated lists.
- **Understand each resource.** Entries explain what it is, what you might use it for, and a first step. Visuals help show the kind of work involved.
- **Save your finds.** Bookmark links and add your own resources in the browser. Export a backup and import it on another device.
- **Explore more.** The expanded library and prompt collection offer additional material for people who want to dig deeper.

## What to expect

This is a large, evolving directory. Featured entries have more detailed explanations; many imported entries come from third-party collections and still need individual review. A working link check shows that a destination responded when checked, not that the software is safe, free, suitable for your needs, or still has the same features. Illustrations are examples, not screenshots of every product.

The finder is a static website. Its catalog and search run in your browser; it does **not** run an AI model or search the live web for new links. Opening external tools, loading optional website previews, or downloading software needs an internet connection. Saved links and personal additions live on your device unless you export a backup.

## Help make it better

Found a broken link, unclear explanation, wrong category, or missing tool? [Open an issue](https://github.com/TheFanGuys/Tool-Finder-for-Dummies-AI-Edition/issues) with the link and what should change. Please include the correct destination when you know it.

## For contributors

The site is plain HTML, JavaScript, JSON, and local images hosted on GitHub Pages. There is no build step for local browsing. Run `python -m http.server 8000` in the repository root and open `http://localhost:8000/` so browser requests for JSON work normally.

- `index.html` contains the home page and featured entries.
- `deep-library.json` and `expanded-data/` contain the larger catalogs.
- `assets/` contains local visual assets.
- `curated-additions.json` and `scripts/apply-curation.py` record reviewed additions.

**Built for curious people who know what they want to do, even when they don't know what the tool is called.**

# Tool Finder route wall hero — December 2, 2026

The owner rejected the earlier orbital image and subtle Canvas overlay because the result looked unchanged. The new hero uses an original perspective image of a vast AI tool library: bands of tiny rectangular tool tiles converge on a luminous search aperture. It has no orbital imagery. `assets/hero-tool-library.webp` is a 211 KB optimized fallback that remains visually distinct when animation is unavailable.

Six actual catalog categories appear as accessible links on the right: Discover, Research, Design, Build, Video & audio and Local AI. The CSS beam sweeps across a perspective grid, while a pointer-following light field reacts to mouse or touch movement. Focus and hover highlight routes. On mobile, links become a two- or three-column grid below the hero text. With reduced motion, the beam stops and all links remain usable. `hero-portal.js` is local JavaScript with no runtime dependency, account, API key or network requirement.

Tool review: the repository includes GSAP, Anime.js, Lottie Web, PixiJS and Three.js. The custom CSS/JS route wall avoids adding a library for one component and preserves the site's static/offline architecture. This is a local review candidate. Before publication check real iPhone Safari tap, scroll, contrast, reduced motion, offline fallback and each category destination on the published site.

## Mobile motion correction

The first route-wall preview still appeared static on iPhone because the mobile media rule hid the scanning beam and the sweep was faint and slow. The revised version keeps the beam visible on mobile, makes the scan brighter and faster, moves horizontal signal lines, and lights six route borders in sequence. A visible Play/Pause control lets the visitor inspect or stop motion. If the device requests reduced motion, motion starts paused and can be explicitly enabled by the visitor. The new preview embeds the image, stylesheet and script under a fresh filename.

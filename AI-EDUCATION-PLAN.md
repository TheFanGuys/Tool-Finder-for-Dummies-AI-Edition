# Tool Finder AI Education section — project plan

Status: planned. This is a separate workstream for a future chat. It does not change the completion status of the existing catalog categories.

## New-chat kickoff rule

When the user tells a new chat to work on the **Tool Finder AI Education section**, first read this plan and `CONTINUATION-PLAN.md`, then ask these **five questions together** before deciding the curriculum or building pages. Do not substitute generic questions, silently assume answers, or call the section complete after a prototype. The user may answer in plain language. If an answer is already explicit in that new chat, restate it briefly and ask only the unresolved part while retaining a total of five numbered prompts.

1. **Who is this for first?** Complete beginners, people who already use ChatGPT, business owners, builders, or a mix? What should a first-time visitor be able to do after the first lesson?
2. **What do you most want to learn?** Rank the subjects that matter most to you: AI basics and terminology, using assistants well, images/video/audio, building apps and agents, local/offline AI, data/privacy/safety, costs, or something else.
3. **How should lessons work?** Do you prefer short illustrated explanations, guided hands-on exercises, videos/audio, interactive demos, quizzes, or a combination? Should a lesson assume an iPhone, a computer, or both?
4. **How deep and broad should the path go?** Should it begin with a simple “start here” course and progress to advanced topics, or work primarily as a searchable reference? How much technical detail and code should appear in the main lesson versus an optional deeper layer?
5. **What sources and examples should shape it?** Which educational links, creators, products, or projects do you want included first? Are there topics or explanations you want emphasized, avoided, or reviewed especially carefully?

After answers, summarize the decisions and build a concrete curriculum and page map for review. The user's answers govern the implementation. Continue the catalog repair work independently if both workstreams run at the same time.

## Product goal

Create a dedicated **AI Education** section within Tool Finder where someone with no technical background can learn AI from first principles and continue to advanced subjects. Explain terms in ordinary language, distinguish what is established from what is changing, show practical examples, and offer a clear next action. The section must function as a useful learning resource, not a list of external links or a marketing page.

## Core requirements

- A welcoming “Start here” route with a visible progression from beginner concepts to practical use and deeper topics. The final scope and order follow the five kickoff answers.
- Short, accurate lessons with concrete examples, diagrams or genuine illustrative demonstrations when helpful, and a plain-language recap. Define technical terms when first used.
- A searchable **keyword glossary**. Every glossary entry has a simple definition, one real example, related terms, and links to the lessons where it appears. Unfamiliar terms in lessons open or link to the matching definition; readers can return to where they left off.
- Cross-links between lessons, glossary entries, and relevant Tool Finder categories and individual tool cards. A tool card should explain why that tool fits the lesson and what a beginner can try. A card should link back to relevant education when useful.
- Space for the user's educational links with a short explanation, source attribution, relevant lesson and glossary tags, and a checked destination. External content supplements the site's own explanation.
- Honest distinctions between AI models, apps, agents, skills, MCP connections, APIs, prompts, training, inference, local/offline use, and cloud services. Clarify costs, privacy, limitations, and changing capabilities where relevant without overwhelming a beginner.
- Search and navigation that work on iPhone Safari, clear reading contrast and accessible controls, and practical offline behavior consistent with the site's static GitHub Pages architecture. Do not require an account or server for the core learning material.
- Editorial quality: source-check factual claims and current product behavior; date material that may change; avoid invented examples presented as real screenshots or output.

## Completion standard for the section

Before calling AI Education complete, implement the agreed curriculum, glossary, cross-links, educational link intake, and mobile/offline behavior; check every internal and external link; test a beginner path end to end on the published site; and record remaining content gaps openly. A single landing page or empty glossary is a milestone, not completion.

## Kyoto dusk visual direction — December 2, 2026

The owner supplied a five-stop palette: #0A1633, #1E3D6E, #8294A8, #EBAE7E, #E66C27. Apply it across the catalog and education section. Maintain readable contrast and preserve genuine card screenshots. A new education page contains 12 lessons, three paths, a 30-term searchable glossary and catalog links. `theme.css` styles the catalog and auxiliary catalog pages; `education.css` styles the course. `education.js` holds lessons and glossary content. The pages identify themselves as independent, not as a government or university property. A production publish and iPhone Safari field check remain pending.

## Ember visual direction — December 2, 2026

After reviewing the palette studies, the owner asked for a more striking visual identity and an original hero image. The current review candidate uses midnight indigo, cobalt, plum and ember accents, with a generated abstract orbit/network hero in `assets/hero-ai-atlas.webp` (1672×941 source, 250 KB optimized). The hero occupies the right side on desktop and sits under a stronger text scrim on mobile. The original image is artwork, not a screenshot of a product. The same art and color tokens carry through the catalog, education page and auxiliary catalog views. Self-contained previews embed CSS and the hero so the iPhone file viewer can display the intended design; only the source files and hero asset are committed. Publication and iPhone field validation are still pending.

## Kyoto dusk refinement

Owner requested a darker orange and stronger use of the original Kyoto dusk palette while keeping the generated AI hero. Current palette: midnight #0A1633, blue #1E3D6E, slate #8294A8, peach #EBAE7E, burnt orange #B64A25. Blue and slate now carry cards and sections; peach marks learning/navigation; burnt orange is reserved for primary actions and thin accents. White on the burnt orange passes a 5.26:1 contrast check. Self-contained v3 previews embed the styling and hero for iPhone viewing. No publication authorized.

## Lantern Dusk review candidate — December 2, 2026

The owner rejected Kyoto dusk and selected Lantern Dusk from the supplied reference set. Replace the saturated orange scheme with sampled swatches: #28344F, #65637A, #C1ACA0, #BDA6A3, #9898A7. The hero image has been edited to a pale champagne and twilight palette and optimized as `assets/hero-lantern-dusk.webp`. The education and catalog preview files embed their styles and artwork for reliable iPhone viewing. White text on the dark swatches and dark text on the light swatches pass a 4.5:1 check. No publication authorized.

## Aurora Field review candidate — December 2, 2026

The owner asked to try Aurora Field after viewing Lantern Dusk. The palette now uses sky blue #8AAED8, mint #9BC79F, field green #487F48, deep forest #0F271A and near black #080A0A, matching the five stops in the supplied image. The hero art was recolored to blue/green and saved as `assets/hero-aurora-field.webp`. The education page progresses through those five colors by section; the catalog uses the same palette in headers, category cards and tool panels. New standalone previews embed CSS and hero artwork for iPhone review. This is a review candidate and remains unpublished.

## Shared Tool Finder mark — December 2, 2026

Replace the placeholder asterisk with an original geometric TF monogram in `assets/tool-finder-mark.svg`: one shared T/F stem and a small selected node. Use the same mark in the catalog, education header and browser favicon. Keep Aurora Field colors. The standalone Aurora logo previews embed the vector art, stylesheet and hero so visual review does not depend on extra local files. Still unpublished.

## Reactive catalog entry point

The catalog homepage now has a local Canvas 2D category atlas over the Aurora Field image. Its six visible nodes are real links to catalog categories. Canvas animation pauses when offscreen or hidden and is static for reduced-motion users. The education page still shares the color system and illustration; it links back to the catalog. See `audit/reactive-hero.md` for rationale and field checks.

## Route wall replacement

The owner rejected the orbital hero and subtle category atlas as visually repetitive. Replace it with `assets/hero-tool-library.webp`, a distinct perspective tool-library image with tile lanes converging on a search aperture, plus six actual category route cards. CSS animates a scanning beam and local JS moves a light field with the pointer. The image is readable without motion; reduced-motion users see static artwork. `hero-portal.js` replaces the old Canvas animation. The education page uses the same new artwork for continuity. No public publish is authorized.

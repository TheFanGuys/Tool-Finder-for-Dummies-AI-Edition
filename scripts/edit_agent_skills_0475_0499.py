"""Individual examples and first steps for Agent skills 475–499."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'googleworkspace/gws-sheets':('Read a sample spreadsheet and calculate one total.','Read Sheets v4 scopes and range syntax. Fetch a small test range, check numeric types and blank cells, and review the exact sheet before writing.'),
'googleworkspace/gws-slides':('Inspect slide titles in a test presentation.','Read Slides v1 resource and object ID rules. Fetch a non-sensitive deck, inspect page order and text, then test edits only on a duplicate.'),
'googleworkspace/gws-workflow':('Connect a test Calendar event to a draft Google Doc.','Read cross-service authentication and workflow commands. Use disposable data, inspect each service scope and output, and verify the final document link.'),
'gooseworks-ai/goose-skills':('Choose one growth skill for a sample service business.','Read the catalog and Quick Start. Pick a narrow content or lead task, supply real audience constraints, and verify all claims and sources.'),
'goul4rt/lgpd-skills':('Review a sample signup form for Brazilian LGPD consent handling.','Read the privacy toolkit scope and installation. Map personal data and consent events in a test app, inspect a sample request flow, and get qualified legal review before production.'),
'greensock/gsap-core':('Animate a sample button and panel with controlled timing.','Read the core tween and easing examples. Use gsap.to in a disposable page, inspect reduced-motion behavior, and check the animation at phone size.'),
'greensock/gsap-frameworks':('Animate a Vue component without leaving an animation running after it unmounts.','Read lifecycle and scoping principles. Build a small component, create its tween after mount, then verify cleanup on navigation.'),
'greensock/gsap-performance':('Smooth a janky card transition on a test page.','Read transform and opacity recommendations. Measure the baseline, change a layout-triggering property to a transform where appropriate, and compare frame behavior.'),
'greensock/gsap-plugins':('Choose a GSAP plugin for a draggable sample card.','Read plugin installation and licensing notes. Install the public gsap package in a test project, register the needed plugin, and inspect touch and keyboard alternatives.'),
'greensock/gsap-react':('Animate a React component on mount and clean it up on unmount.','Read useGSAP and context guidance. Build a disposable component with refs, navigate away and back, and check that duplicate animations do not remain.'),
'greensock/gsap-scrolltrigger':('Reveal a chart section as it enters the viewport.','Read ScrollTrigger registration and start/end rules. Build a test page, check pinning and scrubbing at different widths, and offer a reduced-motion path.'),
'greensock/gsap-timeline':('Sequence a title, subtitle and call-to-action in one short intro.','Read timeline labels and position parameters. Build a three-step animation, replay it, and check timing and readability on a phone.'),
'greensock/gsap-utils':('Map a slider value to an animation scale in a test UI.','Read gsap.utils mapRange and clamp examples. Try known input boundaries, verify output values, and inspect behavior outside the intended range.'),
'hanfang/claude-memory-skill':('Carry a project decision into a later Claude Code session.','Read the hierarchical memory and background update rules. Save a non-sensitive test note, restart a session, check retrieval, and inspect what was persisted.'),
'hanhuark/mechanical-engineering-research-skill':('Outline a thermal-fluid experiment with measurable variables.','Read the research workflow and example. Define a fictional fan-flow question, list measurements and uncertainty, then review equations and sources with a qualified engineer.'),
'harshmaur/apify-reddit-scraper':('Collect a few recent public Reddit discussions about a product category.','Read Apify actor setup and query fields. Run a small date-bounded test, inspect post and comment URLs, and respect platform and privacy requirements.'),
'hasuwini77/3d-logo':('Turn a test logo into a rotating React 3D component.','Read input format and install instructions. Use a logo you own, build the sample, inspect geometry and load time, and preview on mobile.'),
'hedralab/eskill':('Write and validate a narrow Agent Skill for one repeated task.','Read its spec, UX, validation and documentation stages. Draft a small SKILL.md, test realistic triggers, and revise ambiguous steps.'),
'helius-labs/helius-skills':('Find a Helius skill for a read-only Solana asset query.','Open the source catalog when available, inspect the exact skill and API scope, use a test wallet address, and verify the returned asset details independently.'),
'helloo1568/slidemuse':('Turn a short technical paper into an editable presentation.','Read SlideMuse input and narrative guidance. Import a rights-cleared sample, inspect diagrams and citations, and open exported slides for overflow and editing.'),
'hermes-labs-ai/lintlang':('Find an ambiguous tool description in a sample agent configuration.','Read the lint checks for missing bounds and stop conditions. Run on a disposable skill file, inspect each finding, and rewrite only demonstrated ambiguities.'),
'hermes-labs-ai/little-canary':('Screen untrusted page text before an assistant uses it.','Read structural checks and canary model behavior. Feed a harmless test prompt-injection sample, inspect the flag and false positives, and keep the main assistant’s rules separate.'),
'hermoso-ai/hermoso':('Explore a sample ad-research workflow before connecting a live account.','Open the project’s current documentation when available. Check supported media and account scopes, start with read-only research, and review any campaign write separately.'),
'HKTITAN/skills':('Choose a UI design or SVG skill for a small project.','Read the skills catalog and installation command. Install one focused skill, render a test artifact, and inspect output sizes, colors and accessibility.'),
'hlibsuslov/telegram-bot-ui':('Design a test Telegram bot menu with clear button labels.','Read quick start and Mini App options. Build a small keyboard in a disposable bot, test taps and back navigation, and check narrow phone screens.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0475-0499.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

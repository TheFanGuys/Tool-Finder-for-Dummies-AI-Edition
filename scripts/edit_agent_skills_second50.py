"""Individual examples and first steps for imported Agent skills 50–99."""
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
data={
'abdiraimov-otabek/dashboard-design-skill':('Plan a small service dashboard with readable figures and no misleading charts.','Read its Quick Start and choose either web or SwiftUI. Ask an assistant for a three-metric dashboard, then inspect labels, scales and empty states.'),
'Aboudjem/humanizer-skill':('Revise a draft that sounds repetitive while keeping its meaning.','Install with `npx skills add Aboudjem/humanizer-skill -g` as the README shows. Try `/humanizer --file draft.md --voice casual` on a copy and compare facts with the original.'),
'AbubakrChan/product-launch-motion':('Make a short launch clip from a sample product website.','Follow the README’s `npx skills add` instructions. Give it a website URL, preview the resulting clip, and check text, motion and music before sharing.'),
'AceDataCloud/fish-audio':('Turn a short script into a sample spoken recording.','Read the first-time API setup and pricing. Try its text-to-speech request on a short sentence, listen to the result, and inspect the permissions before any voice cloning.'),
'addyosmani/accessibility':('Check keyboard navigation and screen reader labels on a sample page.','Open the original SKILL.md and its evidence-led WCAG workflow. Ask for an audit of one page, reproduce each finding with keyboard or accessibility tools, and fix confirmed issues.'),
'addyosmani/best-practices':('Review a web page for mixed content, risky APIs and code quality.','Read the security and evidence-led sections. Have the agent inspect a test page, then verify each reported issue in the source before changing code.'),
'addyosmani/core-web-vitals':('Improve one slow page based on measured LCP, INP and CLS.','Read the measure-first instructions. Capture baseline metrics, choose the largest confirmed bottleneck, make one change and measure again.'),
'addyosmani/performance':('Set and test a loading budget for a small website.','Read its performance budget and critical rendering path sections. Measure a page, adjust one heavy resource, and compare load time and visual behavior.'),
'addyosmani/seo':('Check whether a page can be crawled and has suitable structured data.','Follow the skill’s technical SEO checklist. Inspect one page’s title, canonical, robots rules and JSON-LD; verify the suggested corrections in the source.'),
'addyosmani/web-quality-audit':('Combine performance, accessibility and SEO checks for one website.','Open the skill’s audit categories and tool routing. Ask for a report on one test page, reproduce the highest-priority findings, and keep evidence with each fix.'),
'adkit/ads-skills':('Draft and inspect an ad campaign without changing a live account.','Read supported platforms and account scopes. Install only the needed skill, prepare a test campaign, and review target, budget and destination before any edit.'),
'agiwhitelist/auteur':('Build a test landing page and inspect its visual quality checks.','Read the install and motion QA sections. Generate one page in a disposable project, run the supplied checks, and preview on phone and desktop.'),
'AgriciDaniel/claude-seo':('Audit one draft site for indexing and on-page SEO issues.','Read the plugin setup and supported audit types. Run a technical audit on a site you own, verify crawlability findings and edit only confirmed problems.'),
'AIDevGTM/gtm-cofounder':('Sketch positioning and a first-user plan for a new product.','Read its GTM diagnosis example. Answer its intake questions for a fictional product, inspect the assumptions and test one proposed outreach message.'),
'akii-technologies-ltd/schema-markup':('Create article or product JSON-LD for one sample page.','Check the supported schema types and choose the one matching your page. Generate JSON-LD, validate it, and compare each field to actual visible content.'),
'aklofas/kicad-happy':('Review a sample KiCad board for design concerns.','Read the repository’s practice example and setup. Use a disposable KiCad project, inspect every reported issue in the schematic or board, and verify electrical claims yourself.'),
'alexgaoth/find-reverse-engineered':('Find an open-source integration for a device with only a cloud app.','Read the workflow criteria. Search for one device, verify that a candidate actually supports the needed function, and inspect its maintenance and permissions.'),
'algorithmic-art':('Create a reproducible generative p5.js sketch.','Open the skill’s philosophy and seeded-randomness instructions. Ask for a small flow-field sketch, run it twice with the same seed, and compare results.'),
'alinaqi/maggy':('Set up a test coding project with explicit task and security rules.','Read the Bootstrap and Maggy setup. Initialize a disposable repository, inspect generated hooks and permissions, then try one atomic task.'),
'Alisa0808/vibe-creating-skill':('Turn a short scene idea into a structured text-to-video prompt.','Read its story and shot guidance. Provide a five-second scene description, inspect the generated camera and mood instructions, and revise what is ambiguous.'),
'allxsmith/bestax':('Prototype a Bulma React form with a consistent theme.','Read the project instructions for components and forms. Build a single test screen, preview its responsive layout, and check form labels and keyboard use.'),
'amirkiarafiei/subagent-cli-skills':('Delegate a bounded test task to a chosen agent CLI.','Read the supported CLIs and setup. Give one agent a small read-only task in a disposable project, then inspect its command and result before allowing file changes.'),
'anasfik/FlutterGuard':('Check a disposable Flutter APK for common security issues.','Read the APK audit and companion app instructions. Analyze a sample release build, inspect findings in the actual package, and treat the report as a starting point.'),
'angular/angular-developer':('Draft an Angular component with suitable state and service boundaries.','Read the skill’s component and architecture guidance. Ask for one small feature in a test app, run Angular checks, and inspect the generated code.'),
'anthropics/algorithmic-art':('Generate a seeded p5.js artwork with a repeatable pattern.','Read the original SKILL.md. Ask for one small sketch, run it in a browser, and check that the same seed reproduces the intended design.'),
'anthropics/brand-guidelines':('Apply Anthropic’s published palette to a sample artifact.','Read the brand color and type rules. Style a disposable sample page, compare it with the instructions, and avoid presenting the result as an official Anthropic asset.'),
'anthropics/canvas-design':('Make a simple poster with a deliberate composition.','Read the design philosophy and output sections. Give the skill one headline and size, render the PNG or PDF, and inspect margins and legibility.'),
'anthropics/doc-coauthoring':('Draft a short proposal through a review and revision loop.','Read the workflow trigger and collaboration steps. Provide an outline, review the first draft for facts and audience, then request a targeted revision.'),
'anthropics/docx':('Create a polished one-page Word document.','Read the DOCX guide’s page size and table gotchas. Generate a sample file, render it, and check layout, formulas and comments where applicable.'),
'anthropics/frontend-design':('Design a small interface grounded in its actual subject matter.','Read the original design principles. Ask for one test page, preview it on desktop and phone, and inspect typography, contrast and controls.'),
'anthropics/internal-comms':('Write a concise progress, plans and problems update.','Read its 3P example. Supply a few factual project notes, draft a short update, and verify every status and date before sharing.'),
'anthropics/mcp-builder':('Plan a small MCP server for a read-only API.','Read the guide’s research and planning phases. Define one safe tool, test its inputs and output locally, and inspect permissions before connecting an assistant.'),
'anthropics/pdf':('Extract and check text from a small PDF.','Read the Quick Start. Try a one-page document, compare extracted text and tables to the original, then render any edited output for review.'),
'anthropics/pptx':('Build a short editable presentation with consistent slides.','Read the PptxGenJS guidance and set slide layout first. Make three sample slides, render the deck, and inspect text overflow and alignment.'),
'anthropics/skill-creator':('Write and test a new skill for one repeatable job.','Follow the skill creator’s draft, test prompt and revision loop. Try several realistic triggers and adjust the instructions where the assistant fails.'),
'anthropics/slack-gif-creator':('Make a small reaction GIF that fits Slack’s limits.','Read the emoji and message size guidance. Render a short loop, inspect frame count and file size, then preview it before uploading.'),
'anthropics/theme-factory':('Choose a consistent color and font system for a draft report.','Read the theme outputs. Apply one palette and type pair to a disposable document, then check contrast, hierarchy and consistency.'),
'anthropics/web-artifacts-builder':('Build a small interactive React artifact.','Read the Quick Start and initialize its sample project. Add one component, run the preview, and inspect generated files before reusing the code.'),
'anthropics/webapp-testing':('Check a local web app’s navigation with Playwright.','Read the server lifecycle helper and testing decision tree. Start a disposable app, run a click-through test, and inspect the browser result and script.'),
'anthropics/xlsx':('Make a sample workbook with working formulas and a chart.','Read the spreadsheet output and recalculation requirements. Build a tiny workbook, run the checker, and open it to inspect values and layout.'),
'Antigravity Skills':('Learn how Antigravity organizes portable agent skill folders.','Read its skill format and installation guidance. Choose one sample skill, inspect SKILL.md and required files, and try it on a small test request.'),
'antvis/ava':('Explore a small dataset and render an interactive chart.','Read AVA’s First Use. Import a sample table, inspect inferred fields and chart definitions, and verify that the chart reflects the original numbers.'),
'anydesign':('Extract a design system from a visual reference.','Read the examples for image, URL and Figma input. Try one public screenshot, inspect the generated design.md tokens, and compare them with the reference.'),
'anysearch-ai/anysearch':('Search the web and a known domain for a focused question.','Read API key and query guidance. Try one non-sensitive question, inspect returned sources and compare relevant pages before using its summary.'),
'apitube/news-api-skills':('Search news on a topic with date and source filters.','Read API setup and install sections. Run a narrow historical query, inspect article dates and publishers, and open the original reporting.'),
'apollographql/apollo-client':('Add a small GraphQL query to a React test app.','Read the client integration guide. Define a sample query, inspect schema and cache behavior, then run the app against a test endpoint.'),
'apollographql/apollo-connectors':('Map a REST endpoint into a GraphQL supergraph.','Read the Connectors specification and schema guide. Try a read-only test endpoint, validate the composed schema, and inspect the actual response.'),
'apollographql/apollo-federation':('Write two small subgraphs that compose correctly.','Read the Federation 2 schema directives. Make a sample entity shared across two subgraphs, run composition, and resolve any reported conflicts.'),
'apollographql/apollo-kotlin':('Fetch one GraphQL field in a Kotlin sample app.','Confirm the target platform and schema source as the guide says. Generate a query client, run a test request, and inspect errors and null handling.'),
'apollographql/apollo-mcp-server':('Expose one read-only GraphQL query to an AI assistant.','Read the MCP server Quick Start and authentication section. Connect a test GraphQL endpoint, inspect tool permissions, and call one safe query.'),
}
assert len(data)==50
found=[]
for row in rows:
 if row.get('c')=='Agent skills' and row['n'] in data:
  use,steps=data[row['n']];row['e']=use;row['h']=steps;found.append(row['n'])
assert len(found)==len(set(found)) and len(found)>=45,('Unexpected second batch',len(found))
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0050-0099.json').write_text(json.dumps([{'name':name,'example':data[name][0],'steps':data[name][1]} for name in found],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

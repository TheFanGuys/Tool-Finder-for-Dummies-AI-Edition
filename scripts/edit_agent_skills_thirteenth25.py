"""Individual examples and first steps for Agent skills 350–374."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'duckdb/read-file':('Inspect the first rows and schema of a local Parquet file.','Read supported formats and local-versus-remote access. Open a disposable sample, check inferred types and nulls, then compare a few rows with the source.'),
'duckdb/read-memories':('Recover a past Claude Code decision from your own session logs.','Read where session logs live and the search scope. Search a distinctive project term, inspect the surrounding messages, and confirm the decision against current files.'),
'duyunzhoudyz/dyz-gongwen-skills':('Draft a correctly formatted sample Chinese official document.','Read document type and GB/T 9704 formatting guidance. Use a fictional notice, inspect headings, seals and layout, and have a qualified reader check formal wording.'),
'e2e-inc/e2e':('Run an end-to-end test of a sample web checkout without payment.','Read web/mobile setup and test-run workflow. Define an observable path, use a disposable app, review generated steps, and reproduce any failure.'),
'eatmoreduck/boss-zhipin-scraper':('Collect a few public job listings from BOSS Zhipin for a test comparison.','Read Chrome CDP and field extraction setup. Use a small query, inspect titles, salary text and dates on original listings, and respect site access controls.'),
'edonadei/evaluate-skill':('Measure whether a coding skill improves a repeatable test task.','Read its with-skill and without-skill run procedure. Choose a small objective task, repeat both conditions, inspect outputs and variance, and avoid judging from one run.'),
'eduardo-sl/go-agent-skills':('Review a small Go routine for concurrency and error handling.','Read the skill catalog and select the relevant concurrency or testing guide. Apply it to a disposable package, run go test and race detection, and inspect proposed changes.'),
'efremidze/swift-patterns-skill':('Improve state ownership in a sample SwiftUI screen.','Read its Swift and SwiftUI patterns. Show the assistant one test view, inspect its state and lifecycle advice, then build and test on the intended platform.'),
'ehmo/platform-design-skills':('Compare a sample form with platform accessibility and design rules.','Read the Apple HIG, Material and WCAG topic organization. Choose the platform and one form, verify every cited rule against current guidance, and preview at mobile size.'),
'elithril/blender-kiln':('Turn a simple object sketch into a game-ready GLB.','Read Blender MCP and source-image prerequisites. Use a disposable sketch, inspect geometry, texture and polygon count in Blender, then export and open the GLB.'),
'emotixco/claude-skills-founder':('Test a startup idea with a short customer-problem brief.','Read the founder skill sequence. Choose validation before pitch or launch, gather real competitor evidence, and label assumptions about demand and price.'),
'EricJujianZou/rederive':('Understand why a small module uses its current data structure.','Read the first-principles reconstruction workflow. Trace requirements and callers, sketch an alternative, compare tradeoffs, then inspect the actual code and tests.'),
'Ericyoung-183/alpha-insights':('Research a public company with dated source evidence.','Read the research harness and citation requirements. Ask a narrow question, inspect original filings or company pages, and separate supported facts from inference.'),
'ethos-link/rails-conventions':('Check a Rails 8 controller change against project conventions.','Read the Rails version and production rules. Apply one small change in a test app, run its tests and lint, and inspect routes, authorization and database behavior.'),
'EveryInc/charlie-cfo-skill':('Build a simple cash runway view for a fictional bootstrapped company.','Read the finance inputs and decision framework. Use sample revenue, expenses and cash, recalculate the figures, and keep assumptions separate from actual financial advice.'),
'everyinfra/everyinfra-agent-plugins':('Find one public-data connector for a test research task.','Read the platform catalog and permission requirements. Choose a read-only public source, inspect returned fields and provenance, and do not attempt to bypass a site challenge.'),
'everyinfra/seo-skills':('Audit a sample site’s search appearance with source-backed findings.','Read the SEO and GEO skill choices. Run one focused audit, verify page metadata and search results directly, and prioritize confirmed problems.'),
'exadel-inc/agentic-readiness-assessment':('Check whether a repository is easy for an AI coding agent to work in.','Read the readiness criteria. Assess a disposable repository for instructions, tests and build reproducibility, verify each reported gap, and fix one high-impact issue.'),
'explorium-ai/vibe-prospecting':('Enrich a fictional B2B prospect list with permitted public company data.','Read data-source and account permissions. Try a small test list, inspect source and freshness of each field, and review privacy and outreach requirements before use.'),
'Expo Skills':('Find the official Expo skill for a sample React Native task.','Open Expo’s skill catalog, choose a specific skill file, check version prerequisites, and test it in a disposable app rather than loading every skill.'),
'expo/expo-dev-client':('Build a development client for a sample Expo app.','Read local-build and TestFlight options. Set up a disposable project, generate a development build, install it on a test device or simulator, and inspect native module behavior.'),
'family-history-research':('Plan a genealogy search for a fictional ancestor.','Read its source and citation workflow. Start with known dates and locations, search one record set, record conflicting evidence, and avoid merging people solely by name.'),
'federicodeponte/autonomous-research':('Draft a short cited paper on a narrow public topic.','Read its research and DOI-check procedure. Supply a limited question, open each cited paper, verify DOI and quoted claims, and mark unsupported conclusions.'),
'figma/figma-create-new-file':('Create a blank test design file in Figma.','Read the Figma connection and file-type options. Choose Design or FigJam, confirm workspace and name, create the empty file, and verify its sharing settings.'),
'figma/figma-generate-library':('Turn a small codebase’s colors and buttons into a draft Figma library.','Read the code inspection and library generation steps. Use a test project, compare extracted tokens and components with source CSS, and review the file before sharing.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0350-0374.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

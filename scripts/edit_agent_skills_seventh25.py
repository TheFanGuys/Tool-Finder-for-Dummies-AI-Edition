"""Individual examples and first steps for Agent skills 200–224."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'cloudflare/web-perf':('Audit a test page’s loading and layout stability.','Read the Core Web Vitals and render-blocking sections. Measure a page first, change one heavy resource, then compare LCP, INP and CLS on the same device.'),
'cloudflare/workers-best-practices':('Review a small Cloudflare Worker before deploying it.','Read the production and wrangler.jsonc conventions. Ask for a review of one test Worker, verify its bindings and error handling, and run local checks.'),
'cloudflare/wrangler':('Test a Worker with a KV binding in a development environment.','Read the command and resource guides. Inspect project configuration, create a test binding, run Wrangler locally, and review deployment targets before publishing.'),
'coderabbitai/skills':('Review a small pull request with an AI code-review workflow.','Read its review and autofix skill choices. Run review-only on a disposable PR, reproduce any finding, and inspect suggested changes before allowing autofix.'),
'Codex Skills':('Find the instructions for adding one useful capability to Codex.','Read the current skills documentation and select a narrow task. Inspect its SKILL.md and prerequisites, try it on a disposable example, and review its output.'),
'ColinGPT9/clips-kitty':('Cut a long test video into short captioned vertical clips locally.','Read local runtime and video prerequisites. Import a short sample, choose a proposed highlight, and inspect framing, captions, and audio before exporting.'),
'composiohq/composio':('Connect a test AI agent to one external app action.','Read the supported integration and managed-auth guide. Use a disposable account, authorize only the needed scope, run a read-only call, and inspect what the agent could access.'),
'Continuum-AI-Corp/orca-replay':('Find why an earlier AI agent run chose a particular tool.','Read the recording and replay setup. Record a small non-sensitive test run, ask a question about one step, and compare the answer with the actual trace.'),
'Copilot Skills':('Give GitHub Copilot a repeatable task instruction for one repository.','Read the current skills format and placement rules. Write a tiny test skill, invoke it on a sample task, and inspect whether Copilot followed the intended instructions.'),
'coreyhaines31/ab-testing':('Plan a test of two homepage headlines with a clear success measure.','Read the skill’s experiment planning questions. Define audience, baseline, metric and stopping rule, then review the proposed variants before implementing them.'),
'coreyhaines31/ad-creative':('Draft several ad headlines for a sample service offer.','Read its creative brief requirements. Supply a specific audience and offer, generate a few variants, and check claims, character limits and destination-page fit.'),
'coreyhaines31/ads':('Sketch a paid search campaign without changing a live account.','Read platform and campaign intake. Set a fictional budget and objective, review targeting and conversion setup, and verify the landing page before any launch.'),
'coreyhaines31/ai-seo':('Check whether a public article answers questions AI search systems might cite.','Read its AI visibility audit criteria. Compare a draft article with original sources, improve clear answers and attribution, then monitor actual referrals rather than promising rank.'),
'coreyhaines31/analytics':('Audit whether a sample signup event is tracked once.','Read its measurement-plan and event-check steps. Define the event, trigger it in a test session, inspect the analytics payload, and remove duplicate or sensitive fields.'),
'coreyhaines31/churn-prevention':('Improve a sample subscription cancellation flow.','Read the cancellation and recovery choices. Map the current steps, draft a truthful save offer, and test that users can still cancel without obstruction.'),
'coreyhaines31/cold-email':('Draft a short B2B introduction for a fictional prospect.','Read its personalization and follow-up guidance. Supply a verifiable business reason for contact, draft one email, and check facts and opt-out requirements before sending.'),
'coreyhaines31/competitors':('Plan a fair comparison page for two products.','Read the comparison-page structure. Collect current primary-source feature and price evidence, draft the page, and label uncertain or changing details.'),
'coreyhaines31/content-strategy':('Choose three article topics for a new service website.','Read its audience and topic-prioritization intake. List user questions and available expertise, rank candidate topics, and verify demand with actual search or customer evidence.'),
'coreyhaines31/copy-editing':('Improve a draft homepage paragraph without changing its claims.','Read the copy-editing checklist. Give the original copy and target reader, review line edits for clarity, and confirm every factual statement stayed accurate.'),
'coreyhaines31/copywriting':('Write a concise hero section for a sample product page.','Read its offer and audience intake. Supply the product facts and desired action, draft a headline and supporting copy, then check that promises match the product.'),
'coreyhaines31/cro':('Identify one reason visitors abandon a test contact form.','Read the conversion-audit framework. Inspect the page and completion data, propose a single measurable change, and compare results rather than assuming an uplift.'),
'coreyhaines31/emails':('Build a three-message onboarding email sequence for a sample app.','Read its lifecycle and trigger guidance. Map who receives each message and when, draft the emails, and test links, unsubscribe and duplicate-send behavior.'),
'coreyhaines31/free-tools':('Plan a small calculator that attracts relevant site visitors.','Read the free-tool planning criteria. Choose one user problem, define inputs and a useful result, make a test prototype, and verify calculations before release.'),
'coreyhaines31/launch':('Prepare a launch checklist for a new feature.','Read its positioning and channel sequence. Define audience, proof and timing, draft a short announcement, and verify product availability and links before publishing.'),
'coreyhaines31/marketing-ideas':('Generate testable promotion ideas for a small SaaS product.','Read the catalog’s idea criteria. Give the product, audience and budget, shortlist a few ideas, and define a measurable low-cost test for each.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0200-0224.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

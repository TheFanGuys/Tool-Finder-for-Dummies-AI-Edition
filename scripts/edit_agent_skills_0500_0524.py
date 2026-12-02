"""Individual examples and first steps for Agent skills 500–524."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'honeydew-ai/honeydew-ai-coding-agents-plugins':('Ask a coding agent to build a metric from a test Honeydew semantic model.','Read the skill catalog and Snowflake or Databricks prerequisites. Choose one narrow modeling task, inspect generated SQL and access scopes, and compare results with source tables.'),
'How to Create Your First Claude Skill':('Write a first skill that checks one kind of document.','Follow the tutorial’s folder and SKILL.md example. Use a narrow trigger, test with two sample requests, and revise instructions that activate incorrectly.'),
'How to Use Skills in Claude Code':('Install one project-scoped skill for a disposable repository.','Read installation and scope options. Place the skill in the test project, invoke it with a matching task, and check which instructions and files were loaded.'),
'hqhq1025/skill-optimizer':('Find why a custom skill rarely triggers in real sessions.','Read session-data diagnosis and rewrite steps. Run it on a disposable skill with recorded test prompts, inspect proposed changes, and repeat the same evaluation.'),
'HUANGCHIHHUNGLeo/claude-real-video':('Extract keyframes and a transcript from a short sample video.','Read scene detection and model-input requirements. Process a rights-cleared clip, compare selected frames and words with the original, and inspect timing.'),
'huggingface/hf-cli':('Download a public model card or dataset file with the Hugging Face CLI.','Read login, repository and file commands. Use a small public resource, verify license and checksum where provided, and inspect local download size.'),
'huggingface/huggingface-gradio':('Build a tiny Gradio demo for a sample text model.','Read app and Spaces deployment instructions. Run locally with test inputs, check error and loading states, then review public access before publishing.'),
'huifer/WellAlly-health':('Organize a sample symptom log into questions for a clinician.','Read data handling and health-scope guidance. Use fictional details, check source references, and do not treat an assistant response as a diagnosis or treatment plan.'),
'hussi9/skill-router':('Check whether Claude Code selects the right skill for a test prompt.','Read routing configuration and installed-skill discovery. Create two distinct sample prompts, inspect chosen skills, and correct ambiguous triggers.'),
'Hyacehila/humanizer-zh-next':('Revise a Chinese grant paragraph for clarity without changing its claims.','Read academic and proposal mode differences. Test on a copy, compare every factual statement with the original, and have a fluent reader review tone.'),
'hyper-elements/email-testing':('Preview a sample HTML email in Outlook and Gmail layouts.','Read rendering and test-send setup. Use a disposable template, inspect mobile and desktop screenshots, and verify links and alt text before sending.'),
'hyper-elements/hyper-elements':('Build a small transactional email as a React component.','Read component rendering and export options. Use fictional order data, preview HTML and text versions, and check layout in an email client.'),
'hyperb1iss/unifly':('Inspect the health of a test UniFi network through a CLI.','Read connection and device scope. Use read-only access first, list a known device, compare reported state with the controller, and review commands before changing settings.'),
'ibelick/ui-skills':('Apply a focused interface quality rule to a sample web form.','Read the evolving constraint list. Choose one rule, implement a test page, and inspect contrast, spacing and keyboard behavior on phone and desktop.'),
'Illyism/seo-skills':('Choose a title or technical audit skill for a draft site.','Read the 17-skill catalog and select one task. Inspect the proposed metadata against actual page content, and verify search-related claims with current sources.'),
'ilyautov/humanizer-ru':('Scan a Russian paragraph for stiff AI-writing patterns.','Read the 64-pattern scanner and revision modes. Run it on a copy, compare meaning and facts line by line, and get fluent-language review.'),
'ilyautov/small-business-ru':('Explore a Russian small-business deadline checklist for a fictional company.','Open the source when accessible, select the specific tax or counterparty skill, and verify current law and dates with an authoritative Russian source before use.'),
'indranilbanerjee/digital-marketing-pro':('Build a small campaign brief from one specialist marketing skill.','Read the 12-part strategy flow and skill catalog. Choose a single audience and channel, inspect assumptions and evidence, then test a draft before spending.'),
'infrasity-labs/dev-gtm-claude-skills':('Plan one developer-focused product announcement.','Read the GTM skill list and choose a launch or positioning skill. Supply actual API use cases, review technical claims, and test messaging with a developer.'),
'Innei/ryugi':('Create a design artboard and review it alongside code changes.','Read artboard and review setup. Use a disposable screen, inspect generated design notes, and compare rendered UI with the proposal.'),
'izzzzzi/assh':('Run a read-only command on a test server through a persistent SSH session.','Read tmux session and paginated output rules. Connect to a disposable host, inspect the target and command, then verify output without granting broad shell access.'),
'JasonColapietro/suede-creator-skills':('Review a sample UI for polish using one focused skill.','Read the design and code-review skill choices. Run a test page through one rubric, inspect evidence for each grade, and verify visual changes.'),
'JayPokale/chisle':('Reduce irrelevant text in an agent’s test tool output.','Read terse prose and output-trimming rules. Try a small code task, compare useful details retained versus tokens saved, and keep errors and evidence visible.'),
'jgsystemsconsulting/jgs-se-knowledge-packs':('Find a systems-engineering reference for a sample requirements task.','Read license and pack index. Choose one pack, inspect original source and reuse terms, and check cited standards before applying it.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0500-0524.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

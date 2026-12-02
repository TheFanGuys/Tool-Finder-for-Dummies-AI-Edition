"""Individual examples and first steps for Agent skills 550–574."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'laulauraluo/ai-code-review-triage':('Review an AI-written PR in three passes before merging.','Read the triage stages. Inspect the diff for scope and risk, reproduce suspected bugs, then run focused tests and document unresolved findings.'),
'lawve-ai/awesome-legal-skills':('Find a skill for comparing two sample contract versions.','Read the catalog and select a specific skill. Use fictional documents, inspect source citations and changed terms, and obtain qualified legal review before reliance.'),
"Lenny's Newsletter":('Explore one practical Claude Code use case from the article.','Read the dated examples and choose a small task, then check current Claude Code documentation and test it in a disposable project.'),
'lindblomstefan/skills-library':('Choose a Claude Code skill by describing a task in ordinary words.','Read the discovery interview flow. Answer its focused questions, inspect recommended skill files and permissions, and install only one relevant option.'),
'Linked-API/linkedin':('Look up a public company profile through a test LinkedIn connection.','Read account, rate and data scopes. Try a read-only query, verify source and freshness, and review recipient and content before any message.'),
'loki-mode':('Inspect how a multi-agent startup plan divides a small task.','Read the 37-agent roles and orchestration prerequisites. Use a fictional product in a disposable workspace, inspect handoffs and costs, and check every output.'),
'luchasarie/bro':('Ask an assistant to restate a technical answer simply.','Read how the skill triggers on the previous reply. Try a short test explanation, compare it with the original for lost caveats, and ask for clarification where needed.'),
'lukstei/slop-grader':('Score a draft document for repeated or vague AI-style phrases.','Read the rule categories and CLI setup. Run it on a copy, inspect matched passages, and revise only patterns that harm clarity.'),
'Lum1104/understand-anything':('Explore how a small codebase’s modules call each other.','Read graph generation and LLM setup. Index a disposable repo, inspect edges against actual imports and calls, and correct any invented relationship.'),
'mailtrap/mailtrap-skills':('Send a test email into a Mailtrap sandbox.','Read API/SMTP credential and sandbox setup. Use a disposable message, inspect rendered HTML, links and headers, and verify no real recipient was used.'),
'makevoid/motion-graphics-music-video-skill-noimage':('Make a short abstract music animation on a Mac.','Read Swift graphics and audio prerequisites. Use a rights-cleared test sound, render a few seconds, and inspect synchronization and exported video.'),
'Maksim-Burtsev/simple-man':('Shorten a verbose assistant answer while preserving its facts.','Read the style rules. Run it on a copy of a test reply, compare caveats and concrete steps, and restore any important detail removed.'),
'manavmishra/zero-slop':('Edit a stiff project description into clearer prose.','Read its fact and formatting preservation rules. Revise a copy, compare every claim and heading with the original, and keep the wording that fits the audience.'),
'Markdown to EPUB Converter':('Turn a short Markdown guide into a readable EPUB.','Read image, heading and metadata requirements. Convert a rights-cleared sample, open the EPUB on a phone, and inspect table of contents and line breaks.'),
'MartinDelophy/edit-timeline-studio':('Create an editable timeline from a short interview clip.','Read caption, voiceover and export formats. Use a test recording, inspect cuts and text against the original, and open the exported timeline in the intended editor.'),
'marvkr/better-design':('Review a sample landing page against a design system.','Read the component and visual guidelines. Choose a focused UI task, preview mobile and desktop, and check typography, contrast and interaction.'),
'massimodeluisa/recursive-decomposition-skill':('Divide a large repository review into smaller evidence-backed tasks.','Read its recursion and context-budget rules. Try a disposable multi-folder repo, inspect summaries against source files, and verify the final synthesis.'),
'Master Claude for Legal':('Compare two fictional NDA drafts and flag changed clauses.','Read the legal skill pack and data handling terms. Use sample contracts, trace each difference to source text, and have counsel review legal conclusions.'),
'materials-simulation-skills':('Check numerical stability in a sample materials simulation.','Read the relevant method and time-step guidance. Run a small known case, compare convergence and units, and verify against a reference result.'),
'mblode/agent-skills':('Run a focused UI quality audit on a sample screen.','Read its skill catalog and choose one rubric. Preview at fixed viewports, inspect findings in the actual page, and fix only confirmed issues.'),
'meodai/skill.color-expert':('Choose an accessible color pair for a sample chart.','Read color-space and contrast references. Test text and non-text contrast at final size, compare alternatives, and avoid relying on color alone.'),
'mercury-mcp':('Find the correct Mercury MCP tool for a test team message.','Read its tool cheat sheet and recipient rules. Use a non-sensitive draft, inspect the destination and parameters, and confirm the result after an authorized send.'),
'MetaMask/metamask-agent-wallet':('Inspect a test wallet’s available actions without transacting.','Read self-custody and approval flow. Use a disposable wallet, review network and token permissions, and examine each proposed transaction before any signature.'),
'mhfed/vn-law-check':('Check a fictional website policy against a Vietnamese-law checklist.','Read jurisdiction and source requirements. Use sample pages, verify current statutes on official sources, and seek qualified legal review before making compliance claims.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0550-0574.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

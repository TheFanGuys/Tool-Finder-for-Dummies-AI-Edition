"""Individual examples and first steps for Agent skills 525–549."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'JimmySadek/video-fetcher-to-markdown':('Turn a short public tutorial into linked Obsidian notes.','Read video and transcription requirements. Process one rights-cleared URL, compare the outline and timestamps to the video, and keep the source link.'),
'jules':('Delegate a small test bug fix to Google Jules.','Read repository access and async task setup. Choose a disposable issue with acceptance criteria, inspect the resulting branch and tests, and review before merging.'),
'k-kolomeitsev/data-structure-protocol':('Store a small project decision in an agent’s graph memory.','Read node and relationship format. Add a non-sensitive decision with its source, retrieve it in a later task, and inspect stale or conflicting links.'),
'kaizen':('Improve one repetitive step in a sample workflow.','Read the continuous-improvement cycle. Measure the current process, propose one small change, test it, and compare results before standardizing.'),
'KalarisLabs/research-agent-skills':('Choose a literature-review skill for a narrow science topic.','Read the 280-skill catalog and one exact SKILL.md. Gather a few primary papers, verify citations and dates, and check calculations before writing conclusions.'),
'karero/croftweaver':('Prototype a service website and audit its search copy.','Read site generation and ongoing SEO workflow. Use fictional business details, preview responsive pages, verify claims, and inspect what automated updates may change.'),
'Kayforkind/reimagine-it':('Redesign a cluttered HTML page without adding invented content.','Read input and output constraints. Supply a disposable page, compare every heading and action before and after, and test navigation on a phone.'),
'kcy4334-lgtm/translate-book-arxiv':('Translate a short arXiv paper excerpt from its LaTeX source.','Read source retrieval and print layout requirements. Use a paper whose license permits the use, compare equations and citations with the original, and inspect rendered pages.'),
'kensaurus/skills':('Find a playbook that triggers on a small coding task.','Read the skill index and activation rules. Choose one skill, run a disposable example, and inspect when it activates and what files it changes.'),
'Kevin7Qi/codex-collab':('Ask Codex for a second opinion from a Claude Code test session.','Read CLI integration and task passing. Use a small review-only prompt, compare both agents’ findings with code and tests, and avoid circular agreement as evidence.'),
'kgraph57/strategy-consulting-visualization':('Make an editable market comparison chart from a small dataset.','Read chart and slide output rules. Provide sourced values, inspect labels, units and scale, and open exported slides to check layout.'),
'KhazP/vibe-coding-prompt-template':('Turn a rough MVP idea into a PRD and repository instructions.','Read its template stages. State users and constraints, review generated technical choices and AGENTS.md, and test one small implementation task.'),
'khendzel/skills-janitor':('Find unused skills in a test agent setup.','Read token audit and usage tracking. Export a list and counts, preview suggested removals, and delete only after confirming a skill is not needed.'),
'kinlace/parent-recap':('Summarize fictional school messages into a short evening brief.','Read email source and privacy requirements. Test with sample messages, verify dates and action items, and inspect recipients before enabling a real digest.'),
'kinprove/genealogy-research-recipes':('Trace a sample family relationship using two independent records.','Read DNA and document evidence recipes. Record source citations and conflicting dates, and do not merge identities based on a name match alone.'),
'kklimuk/docx-cli':('Edit a short Word document through a command-line workflow.','Read DOCX CLI install and supported edits. Use a disposable file, change one heading, render or open the result, and check layout and tracked changes.'),
'kochetkov-ma/brewpage-publish':('Publish a disposable HTML page to a shareable preview link.','Read supported file and folder inputs. Upload a non-sensitive sample, open the returned URL, inspect access settings, and remove it after testing if possible.'),
'Koloyaaa/foreign-academic-translator':('Translate a short academic handout into Chinese with consistent terms.','Read glossary and document format support. Supply a rights-cleared sample, compare technical terms and references to the original, and inspect exported layout.'),
'komal-SkyNET/claude-skill-homeassistant':('Inspect a Home Assistant automation with a coding assistant.','Read connection and action permissions. Use a test entity or read-only state, draft a simple automation, and verify triggers before enabling device control.'),
'krisyangdev/motionboard':('Storyboard a 10-second product launch clip using a shot recipe.','Read the shot catalog and rendering requirements. Choose one visual direction, make a sample, and inspect timing, legibility and rights before export.'),
'kulchankas/paranoid':('Test a disposable app for a reproducible security bug.','Read scope and pentest stages. Use an app you are authorized to test, reproduce a finding, inspect the patch, and rerun verification.'),
'KyungHwanKim-devs/kubegap':('Identify a missing operational check in a test Kubernetes cluster.','Read read-only scope and report sections. Run against a disposable cluster, inspect the Markdown evidence, and verify each gap before changing configuration.'),
'kyy-logs/code-review-gate-skill':('Check a test PR against a documented code-review gate.','Read the JSON finding schema and merge criteria. Run static review, reproduce serious findings, and verify the gate outcome against the actual diff.'),
'LambdaTest/agent-skills':('Select one TestMu AI skill for cross-browser testing.','Read the curated skill list and account requirements. Run a disposable web page through one narrow browser check, inspect screenshots and logs, and reproduce failures.'),
'laolaoshiren/zh-code-reviewer':('Get a structured Chinese-language review of a small code patch.','Read the finding and fix format. Supply a disposable diff, trace any reported bug in the source, and run tests before accepting suggestions.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0525-0549.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

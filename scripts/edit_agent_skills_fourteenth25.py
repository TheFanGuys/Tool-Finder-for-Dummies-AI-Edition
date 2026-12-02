"""Individual examples and first steps for Agent skills 375–399."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'figma/figma-use':('Inspect a sample Figma file’s variables through the Plugin API.','Read its script execution and permission rules. Start with a read-only inspection, review component and variable IDs, then test one reversible canvas edit in a duplicate file.'),
'finishing-a-development-branch':('Close out a small coding branch with a clear review choice.','Read its completion options. Run relevant tests, inspect the diff, choose whether to merge, open a PR or preserve the branch, and document any unresolved issue.'),
'finom/vovk':('Expose a sample Next.js API route as a typed MCP tool.','Read the repository’s current setup and route registration. Use a disposable app, generate one read-only route, inspect the tool schema and authentication, and test locally.'),
'firebase/firebase-ai-logic-basics':('Add one Gemini-powered prompt to a test web app with Firebase AI Logic.','Read SDK and provider setup. Use a disposable Firebase project, send a non-sensitive prompt, inspect response and quota usage, and keep API configuration out of client secrets.'),
'firebase/firebase-app-hosting-basics':('Deploy a test full-stack app to Firebase App Hosting.','Read framework support and billing prerequisites. Use a disposable project, build locally, inspect backend and environment variables, then verify the preview URL.'),
'firebase/firebase-auth-basics':('Add a test sign-in provider to a small Firebase app.','Read provider and authorized-domain setup. Configure a disposable Firebase project, sign in with a test account, then verify sign-out and protected data rules.'),
'firebase/firebase-basics':('Initialize Firebase CLI in a disposable project.','Read CLI installation and project selection. Authenticate, confirm the selected project ID, run a local emulator, and review changes before deploying.'),
'firebase/firebase-data-connect-basics':('Query a small test Cloud SQL dataset through Firebase Data Connect.','Read service and connector setup. Define a sample schema and read-only query, run it locally or in a test project, and inspect generated types and access rules.'),
'firebase/firebase-hosting-basics':('Publish a static test page to Firebase Hosting.','Read site selection and preview-channel guidance. Deploy a disposable page to a preview, open the exact URL, and inspect cache and redirect behavior before live release.'),
'firebase/firebase-security-rules-auditor':('Check whether a sample Firestore collection is open to unintended users.','Read the audit patterns and emulator instructions. Run the rules against test users, reproduce a flagged read or write, and fix confirmed access gaps.'),
'firecrawl/firecrawl-alexandria':('Find the right Firecrawl Alexandria tool for a structured public-data question.','Read the tool discovery and schema guidance. Ask a narrow question, inspect the selected tool and returned fields, then open primary sources for important claims.'),
'fishzjp/qa-skills':('Choose a QA skill to test one changed app feature.','Read the lifecycle skill catalog. Give a test repository and acceptance criterion, run the relevant check, and reproduce findings before reporting quality gains.'),
'foryourhealth111-pixel/Vibe-Skills':('Run a small coding task through staged skill checks.','Read the orchestration and gate rules. Use a disposable project, inspect the plan and each stage output, and verify tests before accepting the final change.'),
'forjd/better-writing':('Revise a short AI-sounding paragraph without inventing facts.','Read the style examples and evaluation notes. Give it a copy of a draft, compare factual claims sentence by sentence, and keep only improvements in clarity.'),
'Frihet-io/frihet-mcp':('Explore a test ERP workflow for invoices and expenses with an AI assistant.','Read MCP connection and data scope. Use a disposable organization, start with a read-only invoice lookup, and inspect permissions before any financial write.'),
'frmoretto/clarity-gate':('Check whether a RAG answer is supported by its retrieved passages.','Read its epistemic verification stages. Ask a test question with known documents, inspect cited spans and unsupported claims, then revise retrieval or answer rules.'),
'frontend-design':('Design a sample page with a deliberate visual hierarchy.','Read the skill’s style and implementation guidance. Give a specific audience and content, preview the page on phone and desktop, and check type, spacing and contrast.'),
'fujibee/agmsg':('Send a small task note between two local coding-agent sessions.','Read setup and session-addressing rules. Use disposable sessions, send a non-sensitive message, verify receipt and attribution, and inspect logs.'),
'Full-Page Screenshot':('Capture an entire public page for a visual audit.','Read Chrome DevTools Protocol and output requirements. Capture a short test page, inspect that its footer and lazy-loaded sections appear, and record the source URL.'),
'fullselfbrowsing/fsb':('Run a read-only action in a signed-in Chromium test profile.','Read FSB connection and permissions. Use a throwaway account, inspect accessible tabs and cookies, perform one safe lookup, and review the result before allowing edits.'),
'fvadicamo/dev-agent-skills':('Use a focused Git skill to review a sample pull request.','Read the repository’s Git and GitHub skill list. Choose one review workflow, inspect branch and diff, run relevant tests, and verify conclusions before merging.'),
'gal-a/qikly':('Test a function against criteria withheld from the coding agent.','Read the independent test generation setup. Use a disposable Python module, state observable behavior, generate pytest checks separately, and inspect failures and false positives.'),
'GanyuanRan/Aegis':('Require evidence for a proposed coding-agent fix.','Read the method pack and verification gates. Try a small test bug, demand file and test evidence for each finding, and compare the patch with expected behavior.'),
'GarethManning/assessment-validity-checker':('Review whether a sample quiz measures its stated learning objective.','Read validity and reliability criteria. Supply a fictional lesson and test, map items to objectives, check ambiguous wording, and pilot the revised questions.'),
'GarethManning/competency-unpacker':('Break a broad skill such as data analysis into observable sub-skills.','Read the unpacking format. State the competency and context, draft measurable behaviors and success criteria, then review them with a subject expert.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0375-0399.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

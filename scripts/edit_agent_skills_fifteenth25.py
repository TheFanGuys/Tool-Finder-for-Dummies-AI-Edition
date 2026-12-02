"""Individual examples and first steps for Agent skills 400–424."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'GarethManning/learning-target-authoring-guide':('Write an observable learning target for a sample course unit.','Read developmental-band and evidence rules. Choose a competency, specify what a learner can demonstrate, and test whether an assessor could see it.'),
'GarethManning/progressive-hint-ladder':('Help a learner solve a math problem without giving away the answer.','Read its graduated hint levels. Start with the lightest prompt, advance only if needed, and check the learner can explain the final reasoning.'),
'GarethManning/regenerative-project-design-orchestrator':('Design a proportionate community learning project.','Read its safeguard and project-size rules. Define learner goals and local partners, identify risks and consent needs, and choose a small pilot with measurable learning.'),
'garrytan/autoplan':('Review a new feature plan from product, design and engineering perspectives.','Read the orchestrated review sequence. Provide a narrow test feature, inspect each review’s evidence and conflicts, and revise the plan before implementation.'),
'garrytan/benchmark':('Measure a page before attempting a performance fix.','Read its baseline and repeat-measurement setup. Run a test page on a consistent device, record Core Web Vitals, change one resource, and compare results.'),
'garrytan/browse':('Click through a sample app and collect real browser screenshots.','Read its browser setup and command scope. Open a disposable app, test one flow with visible controls, and inspect screenshots and URL after each action.'),
'garrytan/canary':('Watch a test deployment for new console errors.','Read monitoring window and rollback signals. Deploy a disposable build, inspect errors and latency against baseline, and decide whether it is healthy.'),
'garrytan/careful':('Prevent a coding agent from running a destructive shell command by surprise.','Read the guarded command patterns. In a disposable repository, propose a harmless cleanup and inspect the warning and approval behavior before relying on it.'),
'garrytan/codex':('Get an independent code review of a small patch through Codex CLI.','Read CLI prerequisites and review modes. Give it a test diff, compare the second opinion with tests and code, and resolve only reproduced findings.'),
'garrytan/design-consultation':('Define typography, color and component direction for a test product.','Read its design consultation prompts. Provide audience and content, review a proposed system and visual risks, then prototype one screen for mobile.'),
'garrytan/design-review':('Compare a rendered page with its intended design and fix one issue.','Read visual audit and atomic commit rules. Capture a test page before changing code, make one targeted fix, and compare screenshots at the same viewport.'),
'garrytan/document-release':('Update release notes after a small feature ships.','Read its documentation inventory and change detection. Compare the actual diff with README and changelog, edit affected sections, and verify dates and commands.'),
'garrytan/freeze':('Keep an AI coding agent from editing outside one test directory.','Read the edit-lock scope. Apply it to a disposable repository, ask for a change inside and outside the boundary, and confirm the outside write is blocked.'),
'garrytan/gstack-upgrade':('Check and update a test installation of gstack.','Read the self-update instructions and release notes. Record the current version, run the documented upgrade in a disposable environment, and test one command afterward.'),
'garrytan/guard':('Combine command warnings and a file edit boundary in a test project.','Read how careful and freeze work together. Define a directory, attempt a safe in-scope edit, and inspect warnings for an out-of-scope or destructive request.'),
'garrytan/land-and-deploy':('Take a reviewed test PR through CI and deployment checks.','Read merge, CI and health-check gates. Use a disposable repo, confirm approvals and target branch, watch deployment, and verify the live test page.'),
'garrytan/office-hours':('Reframe a sample product idea using six founder questions.','Read the office-hours sequence. Answer with real audience evidence, challenge the biggest assumption, and choose one cheap test before building.'),
'garrytan/plan-ceo-review':('Review a feature plan for business impact and scope.','Read the four review modes. Choose the appropriate mode, inspect what was expanded or cut, and compare the result with actual goals and constraints.'),
'garrytan/plan-design-review':('Score a sample interface plan across design dimensions.','Read the scoring rubric. Supply a test screen and target user, inspect each rating’s evidence, and address the clearest usability weakness first.'),
'garrytan/plan-eng-review':('Check architecture and edge cases before building a small API feature.','Read its data-flow and failure-case checklist. Provide the plan and repository context, review the diagram and tests proposed, and resolve assumptions before coding.'),
'garrytan/qa':('Find and fix a broken control in a disposable web app.','Read its QA and atomic-commit workflow. Reproduce the issue in a browser, inspect the proposed fix and tests, and verify the control afterward.'),
'garrytan/qa-only':('Get a browser QA report without changing code.','Read the report-only mode. Run it against a test page, inspect screenshots and reproduction steps, and confirm findings manually before assigning fixes.'),
'garrytan/retro':('Summarize a small team’s completed work from actual repository history.','Read the weekly retro data rules. Use a test period, verify commits and PR ownership, and discuss blockers without treating shipping count as the only measure.'),
'garrytan/review':('Find a production-risk edge case in a small PR.','Read its Staff Engineer review checklist. Inspect changed code, trace callers and failure paths, and reproduce any claimed bug with a focused test.'),
'garrytan/setup-browser-cookies':('Test importing browser cookies into a separate headless session.','Read the cookie source, destination and security implications. Use a throwaway account, confirm exactly what is copied, test one read-only page, and revoke the session afterward.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0400-0424.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

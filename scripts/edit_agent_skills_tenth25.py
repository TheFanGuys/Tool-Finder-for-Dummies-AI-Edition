"""Individual examples and first steps for Agent skills 275–299."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'datadog-labs/dd-monitors':('Review a test alert threshold for a Datadog service.','Read pup CLI monitor commands and current configuration. Query an existing test monitor, draft a threshold change, and inspect its notification target before applying it.'),
'datadog-labs/dd-pup':('Query one Datadog resource through the pup command-line client.','Read CLI installation and auth scope. Configure a read-only test token, request a small list such as services, and inspect JSON output without writing changes.'),
'DeadInternetStudios/100x-engineer-skill':('Check a small code change with independent model review and a formal assertion.','Read its review and verification gates. Use a disposable repository, define one invariant, run checks, and compare claims with tests and source before merging.'),
'deanpeters/acquisition-channel-advisor':('Compare two customer acquisition channels for a sample SaaS product.','Read the unit-economics intake. Supply plausible cost and conversion data, calculate payback for each channel, and flag assumptions requiring real measurement.'),
'deanpeters/ai-shaped-readiness-advisor':('Assess whether one business process is ready for AI-assisted automation.','Read its five competency areas. Describe a real workflow and data constraints, score each area with evidence, and identify a small reversible pilot.'),
'deanpeters/altitude-horizon-framework':('Plan how a product manager’s decisions change at director scope.','Read the scope and time-horizon framework. Apply it to a fictional portfolio decision, separate near-term team tasks from longer-term organizational choices, and review tradeoffs.'),
'deanpeters/business-health-diagnostic':('Find warning signs in a sample SaaS business dashboard.','Read the diagnostic inputs. Supply a small fictional set of retention, growth and margin metrics, recompute ratios, and prioritize only issues supported by the figures.'),
'deanpeters/company-research':('Prepare a source-backed profile of a competing company.','Read the research checklist. Gather primary pages and dated filings for one company, separate facts from inference, and verify citations before using the profile.'),
'deanpeters/context-engineering-advisor':('Reduce irrelevant material sent to a coding agent.','Read its context diagnosis. Try a small repository task, identify which files were truly needed, set a focused retrieval rule, and compare answer quality and token use.'),
'deanpeters/customer-journey-map':('Map a sample buyer’s path from first visit to support request.','Read the journey-map stages and evidence fields. Use a fictional scenario, add touchpoints and pain points, then test the map against real customer interviews.'),
'deanpeters/customer-journey-mapping-workshop':('Run a short workshop to identify friction across a service experience.','Read its workshop agenda. Define one customer scenario, collect participant observations by stage, and record evidence and owners for proposed fixes.'),
'deanpeters/director-readiness-advisor':('Identify skills a product manager would need for a director role.','Read the four situation prompts. Use a fictional career case, collect concrete examples of scope and influence, and identify one practice opportunity.'),
'deanpeters/discovery-interview-prep':('Draft neutral questions for a customer interview.','Read its research-goal and Mom Test guidance. Pick one behavior to learn about, draft open questions about past actions, and remove leading or hypothetical sales prompts.'),
'deanpeters/discovery-process':('Work from a product problem statement to a small validation test.','Read the frame, research, synthesis and validation stages. Start with a narrow problem, gather a few observations, state a hypothesis, and define what would disprove it.'),
'deanpeters/eol-message':('Draft an honest notice that a sample product feature is ending.','Read the deprecation communication checklist. Specify actual dates, alternatives, data export and support path, then review wording with affected users before sending.'),
'deanpeters/epic-breakdown-advisor':('Split a large product feature into testable small stories.','Read the nine splitting patterns. Give one oversized epic, choose a vertical slice, and check that it delivers observable value without hidden dependencies.'),
'deanpeters/epic-hypothesis':('Turn a feature proposal into a measurable experiment.','Read the hypothesis template. State who benefits, what behavior should change and by when, then define baseline and a falsifying result.'),
'deanpeters/executive-onboarding-playbook':('Draft a 30-60-90 day listening and diagnosis plan for a fictional product leader.','Read the transition phases. List stakeholders, existing metrics and decision rights, schedule fact-finding first, and avoid promising unvalidated changes.'),
'deanpeters/feature-investment-advisor':('Compare two product features using cost, value and strategic fit.','Read the scoring criteria. Supply realistic estimates and uncertainty ranges, score both options, and test whether the ranking changes under different assumptions.'),
'deanpeters/finance-based-pricing-advisor':('Estimate how a price change affects revenue and churn.','Read its financial input definitions. Model a fictional customer cohort with old and new prices, calculate sensitivity, and validate with real willingness-to-pay evidence.'),
'deanpeters/finance-metrics-quickref':('Check the formula for a SaaS metric before making a chart.','Read the metric definition and benchmark caveats. Recalculate one example from raw counts, label the reporting period, and avoid mixing gross and net measures.'),
'deanpeters/jobs-to-be-done':('Describe the outcome a customer wants from a product.','Read the JTBD interview framework. Gather a past purchase story, identify the trigger and desired progress, and separate observations from guessed motivations.'),
'deanpeters/lean-ux-canvas':('Frame a small feature experiment on a Lean UX canvas.','Read the canvas sections. Fill in business problem, users, outcomes, hypotheses and test, then check each assumption has a way to gather evidence.'),
'deanpeters/opportunity-solution-tree':('Connect a desired outcome to customer opportunities and possible solutions.','Read the tree structure. Start with one measurable outcome, add interview-backed needs, brainstorm two solutions, and choose a small test for the riskiest branch.'),
'deanpeters/pestel-analysis':('Scan external forces that may affect a sample business plan.','Read the six PESTEL factors. Gather dated primary evidence for each relevant factor, identify an impact and uncertainty, and revisit assumptions as conditions change.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0275-0299.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

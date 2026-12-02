"""Individual examples and first steps for Agent skills 300–324."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'deanpeters/pol-probe':('Test whether users understand a prototype before building the full feature.','Read its proof-of-learning experiment format. State one risky assumption, create a low-cost probe, define what evidence would change your mind, and record the outcome.'),
'deanpeters/pol-probe-advisor':('Choose a prototype style for an uncertain product idea.','Read the feasibility, task-focused, narrative, synthetic and visual options. Describe the risk, choose the lightest test that addresses it, and review what that test cannot prove.'),
'deanpeters/positioning-statement':('Draft a clear positioning statement for a sample service.','Read the target, problem, category and differentiation fields. Fill them with evidence, compare the statement with competitor claims, and test it with a potential customer.'),
'deanpeters/positioning-workshop':('Facilitate a short positioning discussion with a small team.','Read its adaptive question sequence. Gather customer evidence and alternatives, answer one question at a time, and document unresolved disagreements before final wording.'),
'deanpeters/prd-development':('Create a product requirements draft for a small app feature.','Read the problem-to-metrics sequence. Supply research, users and constraints, draft a narrow PRD with acceptance criteria, and mark assumptions that still need validation.'),
'deanpeters/press-release':('Write a future announcement to clarify what a proposed product must deliver.','Read the Working Backwards structure. Draft a fictional release with customer benefit and proof, then identify promises the team cannot yet substantiate.'),
'deanpeters/prioritization-advisor':('Choose a sensible way to compare three competing feature ideas.','Read when to use RICE, ICE, Kano and other frameworks. Supply decision context and evidence quality, apply the chosen method, and test how uncertain inputs affect the ranking.'),
'deanpeters/problem-framing-canvas':('Reframe a vague problem before choosing a solution.','Read the inward, outward and reframe stages. List current assumptions and external evidence, write a revised problem statement, and check it with affected users.'),
'deanpeters/problem-statement':('State a customer problem in observable terms.','Read its evidence requirements. Describe who experiences the problem, when and how often, add supporting observations, and remove a proposed solution from the statement.'),
'deanpeters/product-strategy-session':('Plan a multi-week product strategy workshop.','Read its positioning, problem, exploration and roadmap phases. Set participants and evidence, schedule decisions across sessions, and record open assumptions and owners.'),
'deanpeters/proto-persona':('Draft a provisional user persona before interviews.','Read the hypothesis fields. Describe one likely user and their task, label every assumption, then revise the persona after real interviews.'),
'deanpeters/recommendation-canvas':('Plan an AI recommendation feature with clear data inputs and user control.','Read the canvas questions. Define what is recommended, available signals, feedback and success measure, then test a small example for errors and unwanted bias.'),
'deanpeters/roadmap-planning':('Turn a few product goals into a sequenced roadmap.','Read the input, epic and communication stages. Gather evidence and dependencies, draft near-term outcomes rather than promises, and review capacity with the team.'),
'deanpeters/saas-economics-efficiency-metrics':('Calculate customer acquisition cost and payback for sample SaaS data.','Read metric formulas and period definitions. Compute CAC, LTV and payback from a small table, verify inputs and cohort boundaries, and label assumptions.'),
'deanpeters/saas-revenue-growth-metrics':('Chart monthly recurring revenue and retention from a sample cohort.','Read MRR, ARR, churn and NRR definitions. Recalculate each from raw accounts and dates, avoid mixing periods, and check expansion and contraction separately.'),
'deanpeters/skill-authoring-workflow':('Write one narrow product-management skill for an AI assistant.','Read its choose, validate, documentation and package stages. Draft SKILL.md for a small repeatable task, test several triggers, and revise ambiguous instructions.'),
'deanpeters/storyboard':('Show a user’s feature journey in six simple frames.','Read the narrative storyboard format. Choose one user goal, sketch actions and outcomes in order, and check the sequence with someone unfamiliar with the feature.'),
'deanpeters/tam-sam-som-calculator':('Estimate the reachable market for a sample product.','Read the market-size formulas and citation rules. Use dated primary data, show each narrowing assumption from TAM to SAM to SOM, and test a range instead of one precise-looking guess.'),
'deanpeters/user-story':('Write a user story with a concrete acceptance test.','Read the Mike Cohn and Gherkin formats. Describe one user goal, add Given/When/Then cases for success and failure, and confirm each is testable.'),
'deanpeters/user-story-mapping':('Arrange feature stories along the user’s actual workflow.','Read the story mapping approach. Lay out activities and tasks, choose a thin first release, and check that it completes an end-to-end user job.'),
'deanpeters/user-story-splitting':('Break a large account-management story into smaller releasable pieces.','Read the eight splitting patterns. Pick one boundary, write a smaller story with its acceptance criteria, and verify it still delivers a useful outcome.'),
'deanpeters/vp-cpo-readiness-advisor':('Assess readiness for broader product leadership responsibilities.','Read its transition and CEO-interview framework. Use concrete examples of strategy and organizational decisions, identify evidence gaps, and set a practice goal.'),
'deanpeters/workshop-facilitation':('Create a timed agenda for a product decision workshop.','Read the numbered facilitation recommendations. Set an explicit outcome, timebox individual reflection and discussion, and end with decisions, owners and open questions.'),
'dembrandt/dembrandt-skills':('Review the typography and hierarchy of a sample website screen.','Read the design-system skill list and choose one focused review. Provide a test screenshot, inspect contrast and spacing suggestions, and verify them at phone size.'),
'deusyu/translate-book':('Translate a short public-domain document while preserving structure.','Read PDF, DOCX and EPUB support and resume workflow. Use a small rights-cleared sample, compare translated passages with the original, and inspect formatting before scaling.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0300-0324.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

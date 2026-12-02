"""Individual examples and first steps for Agent skills 250–274."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'crawlbase/storage-delete':('Delete one known disposable page from Crawlbase test storage.','Read the required rid and token scope. Confirm the test document ID, request its deletion, then list storage to verify it is gone.'),
'crawlbase/storage-get':('Inspect one saved public page from Crawlbase storage.','Read the storage-get response formats. Retrieve a known test rid as JSON, compare its URL and timestamp with the original crawl, and keep auto-delete disabled.'),
'crawlbase/storage-list':('Review IDs of pages saved by a test Crawlbase token.','Read the scroll pagination and 1,000-record limit. List the first test page, follow a cursor only as needed, and compare IDs with the collection count.'),
'CSS-Electronics/cansub-reverse-engineering':('Decode a short recorded vehicle CAN-bus signal into a test DBC definition.','Read hardware and recording prerequisites. Use a permitted sample log, isolate a changing signal, compare it with a known measurement, and inspect the generated DBC mapping.'),
'csthink/dashmotion':('Turn a small Mermaid system diagram into an animated explainer.','Read self-host and input format instructions. Supply a three-node diagram, preview the animation, and check labels and timing before export.'),
'CSV Data Summarizer':('Summarize a small CSV of sample service calls.','Read its input and output requirements. Provide a non-sensitive CSV, compare reported totals and missing values with the original rows, and inspect any chart labels.'),
'Cursor Skills':('Add a narrow Agent Skill to Cursor for a repeatable code review.','Read Cursor’s current skills format and directory placement. Install a test skill in a disposable project, invoke it once, and inspect which files it used.'),
'cyperx84/claude-skills-mental-models':('Compare two decision-making models for a sample project choice.','Read the included model files and how to add your own. Choose a relevant model, give a low-stakes decision, and inspect assumptions rather than treating the result as a verdict.'),
'cypress-io/cypress-author':('Generate one Cypress test for a sample login form.','Read its authoring and repair rules. Point it at a disposable app, review generated selectors and assertions, run Cypress, and fix any flaky wait.'),
'cypress-io/cypress-docs':('Find current Cypress guidance for intercepting a network request.','Read its official documentation search workflow. Ask a focused question, open the returned Cypress page, and confirm the example matches your installed version.'),
'cypress-io/cypress-explain':('Understand why a Cypress test clicks a specific element.','Read the explanation skill and provide a short test file. Compare its plain-language account with actual selectors, fixtures and assertions before changing code.'),
'czlonkowski/n8n-code-javascript':('Transform two fields in an n8n Code node using JavaScript.','Read its item-input and output-shape patterns. Try a sample workflow with two items, run the node, and verify that both outputs retain the required JSON structure.'),
'czlonkowski/n8n-code-python':('Normalize text in a sample n8n Python Code node.','Read n8n Python runtime limitations and item access patterns. Test with a small input, inspect output items, and avoid assuming unsupported Python packages exist.'),
'czlonkowski/n8n-expression-syntax':('Insert a previous node’s field into an n8n email subject.','Read the $json and $node expression examples. Use test input, preview the expression result, and handle a missing field before enabling the workflow.'),
'czlonkowski/n8n-mcp-tools-expert':('Choose the right n8n MCP tool for checking a test workflow.','Read tool-selection and node-format rules. Ask for a read-only lookup first, inspect the returned node schema, then draft a change separately.'),
'czlonkowski/n8n-node-configuration':('Set up an HTTP node with valid credentials and downstream fields.','Read dependency and AI-connection rules. Configure a disposable node, run it with test data, and inspect error and success outputs before connecting other nodes.'),
'czlonkowski/n8n-validation-expert':('Explain and repair a validation error in a sample n8n workflow.','Read its error catalog. Run validation, locate the exact node and field, change one setting, and rerun validation and the workflow.'),
'czlonkowski/n8n-workflow-patterns':('Build a test webhook that writes one record to a database.','Read the webhook and database pattern. Use a disposable endpoint, send sample JSON, inspect retry and failure behavior, and verify the saved row.'),
'd1vai/d1v':('Preview a test web project before deploying it.','Read its preview and production-confirmation rules. Deploy to a disposable environment, open the preview, and inspect logs and destination before any production action.'),
'dankofly/perfectify':('Use explicit approval gates in a test agent task graph.','Read the DAG and approval-state instructions. Set up a harmless two-step task, confirm it pauses at the gate, and inspect the record before allowing the second step.'),
'dannwaneri/spec-writer':('Turn a vague feature idea into a short implementation spec.','Read its spec, plan and task output formats. Supply a goal and constraints, inspect missing assumptions, then review the task list against the actual repository.'),
'danoszz/penthera':('Run offline security rules over a disposable code repository.','Read the supported checks and install requirements. Scan a test project, inspect a reported dependency or secret issue in the original files, and rerun after a confirmed fix.'),
'datadog-labs/dd-apm':('Inspect a slow request trace in a test Datadog APM service.','Read pup CLI authentication and APM query inputs. Use a read-only test account, filter to one service and time range, and compare the trace with application logs.'),
'datadog-labs/dd-docs':('Find Datadog’s current setup documentation for one feature.','Read the LLM-optimized index use. Search a precise product term, open the official page, and verify that the instructions match your account and agent version.'),
'datadog-labs/dd-logs':('Find a known test error in Datadog logs.','Read pup CLI filters and archive operations. Start with a read-only time-bounded query, inspect timestamps and service tags, and do not archive logs as part of a search.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0250-0274.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

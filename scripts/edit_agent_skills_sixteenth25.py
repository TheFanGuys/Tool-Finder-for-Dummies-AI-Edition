"""Individual examples and first steps for Agent skills 425–449."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'garrytan/setup-deploy':('Configure a test deployment target for a reviewed PR.','Read the one-time setup and environment requirements. Use a disposable project, inspect secrets and destination, run a preview deployment, and verify health checks.'),
'garrytan/ship':('Prepare a small change for review without merging it.','Read its branch sync, test and coverage gates. Run on a disposable repository, inspect the diff and opened PR, and confirm CI results before asking for merge.'),
'garrytan/unfreeze':('Remove a temporary file edit lock after a debugging task.','Read the lock state and release instructions. In a test project, verify the current boundary, unfreeze it, and confirm normal edits are restored.'),
'GAURAV-1313/codecall':('Check whether you understand code an AI agent wrote.','Read quiz and debugging-drill modes. Give it a small test patch, answer a data-flow question, then trace the actual code to verify the explanation.'),
'get-shit-done':('Turn a vague coding request into a focused plan and checkpoints.','Read its context and spec workflow. Use a disposable feature, define acceptance criteria and a small first slice, then review each completed checkpoint against the repository.'),
'gfargo/tui-design-skill':('Make a terminal menu readable and keyboard friendly.','Read TUI layout and interaction rules. Build a sample three-choice screen, test narrow terminal widths and keyboard movement, and inspect contrast and help text.'),
'GiaSip/giasip-research':('Produce a short source-linked report on a narrow public question.','Read its citation and unresolved-check requirements. Open the original sources, compare dates and claims, and leave uncertain points explicitly marked.'),
'git-pushing':('Push a test branch after checking the exact files and target.','Read its Git operation and branch safeguards. Inspect status and diff, commit only intended files, push a disposable branch, and verify the remote commit.'),
'gitroomhq/postiz-agent':('Schedule a draft social post through Postiz in a test account.','Read connection and supported-platform requirements. Select one account, review content and schedule in the preview, and verify the queued item before live publishing.'),
'gokapso/automate-whatsapp':('Prototype a WhatsApp reply workflow for a test number.','Read webhook and agent workflow setup. Use an isolated test account, send a sample message, inspect the proposed response and delivery logs, and review consent before automation.'),
'gokapso/integrate-whatsapp':('Connect a test WhatsApp number and receive one webhook event.','Read account and webhook verification steps. Register a disposable endpoint, send a test message, inspect signature and payload, and review send permissions.'),
'gokapso/observe-whatsapp':('Diagnose a test WhatsApp message that did not arrive.','Read health-check and delivery-status tools. Trace one message ID through webhook and provider logs, check timestamps, and confirm the actual failure reason.'),
'gomarble-ai/marketing-agent':('Inspect sample Meta and Google Ads performance through an AI agent.','Read GoMarble MCP scopes. Start with a read-only test account, request one dated campaign report, recalculate totals, and review any proposed budget changes separately.'),
'gongdear/cline-pilot':('Give Cline CLI a bounded coding task with the right files.','Read delegation and context management setup. Use a disposable repo, specify one file and acceptance test, then inspect Cline’s commands, diff and result.'),
'google-gemini/gemini-api-dev':('Make a minimal Gemini API request in a sample app.','Read current model and SDK guidance. Use a test key and non-sensitive prompt, inspect response and token usage, and compare code with the official API example.'),
'google-gemini/gemini-interactions-api':('Prototype a short multi-turn Gemini interaction.','Read request and response lifecycle for the Interactions API. Use a disposable app, send two test turns, inspect state and streaming behavior, and handle errors.'),
'google-gemini/gemini-live-api-dev':('Build a test real-time voice exchange with Gemini Live.','Read bidirectional stream and audio format requirements. Use a short non-sensitive recording, verify latency and turn boundaries, and inspect connection cleanup.'),
'google-workspace-skills':('Choose one Google Workspace integration for a test task.','Open the suite catalog and locate a specific Gmail, Calendar or Docs skill. Read its access scopes, try a read-only request on test data, and review any write permission separately.'),
'google/cloud/agent-platform-skill-registry':('Find one existing skill in a test Agent Platform registry.','Read registry search and creation commands. Use a test project, search by a narrow term, inspect skill metadata and permissions, and avoid creating a duplicate.'),
'google/cloud/alloydb-basics':('Inspect a test AlloyDB cluster before planning a change.','Read cluster, instance and backup commands. Confirm project and region, request read-only status, and review backup and cost implications before mutation.'),
'google/cloud/bigquery-basics':('Run a small read-only BigQuery query against a public dataset.','Read dataset and job selection. Set a test project and query limit, inspect schema and bytes processed, then verify the resulting aggregate.'),
'google/cloud/cloud-run-basics':('Review a test Cloud Run service configuration.','Read service and job operations. Confirm project, region and revision, inspect environment and access settings, then deploy only to a disposable service.'),
'google/cloud/cloud-sql-basics':('Inspect a test Cloud SQL instance and its backup state.','Read resource and connection guidance. Confirm project and instance, query status and backup configuration, then review any proposed change and cost.'),
'google/cloud/firebase-basics':('Choose the right Firebase guidance for a test app.','Read the project detection and topic-routing rules. Inspect existing Firebase config, select a focused auth, hosting or database skill, and test in an emulator.'),
'google/cloud/gemini-agents-api':('Inspect a custom agent resource on a test Gemini Enterprise Agent Platform.','Read Agent resource and authentication operations. Confirm project and resource ID, perform a read-only lookup, and review tools and permissions before updating it.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0425-0449.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

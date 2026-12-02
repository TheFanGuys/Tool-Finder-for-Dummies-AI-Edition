"""Individual examples and first steps for Agent skills 450–474."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'google/cloud/gemini-api':('Send a simple non-sensitive prompt from a test Google Cloud app.','Read its Gen AI SDK version and credential requirements. Use a disposable project, make one request, inspect response and token usage, and check current model names.'),
'google/cloud/gke-basics':('Choose between GKE Autopilot and Standard for a sample service.','Read the key selection rules. State workload needs, compare cluster cost and control, create only a test configuration, and verify region and permissions.'),
'google/cloud/google-cloud-networking-observability':('Investigate a failed connection between two test Cloud Run services.','Read the results-first procedure. Confirm project, region and time range, inspect relevant logs and metrics, then test a specific network hypothesis.'),
'google/cloud/google-cloud-recipe-auth':('Pick an appropriate identity for a local development script.','Read human versus workload authentication guidance. Identify the exact API and scope, use short-lived test credentials, and verify permissions without embedding a key.'),
'google/cloud/google-cloud-recipe-onboarding':('Set up a disposable Google Cloud project for a first tutorial.','Read prerequisites and account setup. Confirm billing implications, select a test project and region, enable only the required API, and clean up resources afterward.'),
'google/cloud/google-cloud-waf-cost-optimization':('Find the largest cost driver in a sample Cloud bill.','Read the cost pillar’s visibility and allocation guidance. Inspect dated billing data, attribute a resource, propose one reversible change, and estimate savings with assumptions.'),
'google/cloud/google-cloud-waf-operational-excellence':('Review whether a sample service is ready for on-call operation.','Read operational readiness principles. Check runbook, monitoring, ownership and change process, then record gaps with evidence and a responsible owner.'),
'google/cloud/google-cloud-waf-performance-optimization':('Improve latency of one test API under a fixed workload.','Read resource allocation and measurement guidance. Capture baseline latency and throughput, change one bottleneck, then compare the same load test.'),
'google/cloud/google-cloud-waf-reliability':('Set a realistic uptime goal for a sample user-facing service.','Read user-experience reliability principles. Define an SLO and error budget, identify single points of failure, and test one recovery path.'),
'google/cloud/google-cloud-waf-security':('Review a test service for excessive access and exposed secrets.','Read security pillar workflow. Inventory identities and data, inspect IAM and logging, reproduce a finding safely, and prioritize least-privilege changes.'),
'google/cloud/google-cloud-waf-sustainability':('Compare resource usage for two test deployment shapes.','Read shared-responsibility and measurement principles. Compare utilization and region choices, estimate energy-related effects with caveats, and avoid a claim without data.'),
'googleworkspace/gws-admin-reports':('Read a small date-bounded Workspace login audit for a test domain.','Read reports_v1 resource and admin scope requirements. Run a read-only query for a known test user, inspect timestamps and event types, and keep private audit data restricted.'),
'googleworkspace/gws-calendar':('Find an open hour on a test calendar.','Read Calendar v3 authentication and helper commands. List events in a narrow range, check timezone and attendee visibility, and review before creating anything.'),
'googleworkspace/gws-chat':('List messages in a test Google Chat space.','Read Chat v1 scopes and helper commands. Select one allowlisted space, perform a read-only lookup, and inspect sender and timestamp before any reply.'),
'googleworkspace/gws-classroom':('Inspect a sample class roster and assignment.','Read Classroom v1 resource and role requirements. Use a disposable class, request only the needed fields, and check student privacy before any changes.'),
'googleworkspace/gws-docs':('Extract headings from a test Google Doc.','Read Docs v1 scopes and document structure. Fetch a non-sensitive document, inspect text and tables, and review revision information before editing.'),
'googleworkspace/gws-drive':('Find a file in a test shared drive.','Read Drive v3 query and permission rules. Search a narrow folder, inspect owner and sharing status, and confirm the exact file before moving or deleting it.'),
'googleworkspace/gws-events':('Subscribe a test app to one Workspace event type.','Read events_v1 subscription prerequisites and delivery. Use a disposable resource, verify a sample notification, and remove the subscription after testing.'),
'googleworkspace/gws-forms':('Read the questions in a sample Google Form.','Read Forms v1 resource and response scopes. Fetch a test form, inspect item IDs and choices, and review the destination before editing or sharing.'),
'googleworkspace/gws-gmail':('Find one test email and summarize its action items.','Read Gmail v1 scopes and helper commands. Search a narrow mailbox query, inspect the full thread and sender, and review any draft separately before sending.'),
'googleworkspace/gws-keep':('List a few notes in a disposable Google Keep account.','Read Keep v1 authentication and note resource commands. Fetch a test note, verify title and content, and inspect sharing before updating or deleting.'),
'googleworkspace/gws-modelarmor':('Screen a test user prompt before passing it to a model.','Read Model Armor v1 template and filter configuration. Use non-sensitive adversarial samples, inspect decision details, and test for false positives.'),
'googleworkspace/gws-people':('Find the profile of a contact in a test account.','Read People v1 scopes and field masks. Query by a known test name, inspect source and email fields, and avoid writing to the wrong contact.'),
'googleworkspace/gws-shared':('Configure the shared gws CLI for a read-only test command.','Read installation, authentication and global flags. Use a disposable account with minimum scopes, run a help or list command, and inspect the selected project and output format.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0450-0474.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

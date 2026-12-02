"""Individual examples and first steps for Agent skills 600–624."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'microsoft/azure-ai-voicelive-ts':('Build a short real-time voice exchange in a TypeScript test app.','Read the VoiceLive TypeScript audio and connection setup. Stream a non-sensitive sample, inspect turn boundaries and latency, and close the session.'),
'microsoft/azure-appconfiguration-java':('Read a test feature setting in a Java service.','Read Maven and endpoint setup. Use a disposable configuration store, fetch a known key, inspect labels and refresh behavior, and avoid embedding credentials.'),
'microsoft/azure-appconfiguration-py':('Toggle a test feature flag in a Python app.','Read the Python package and refresh guidance. Point at a disposable store, compare behavior with flag on and off, and check fallback when configuration is unavailable.'),
'microsoft/azure-appconfiguration-ts':('Refresh a test setting in a TypeScript web service.','Read the JavaScript client and feature flag examples. Change a non-sensitive key in a test store, verify dynamic refresh, and handle missing values.'),
'microsoft/azure-communication-callautomation-java':('Prototype a phone menu in a Java test service.','Read Call Automation event and IVR setup. Use test numbers, inspect webhook events and speech prompts, and verify consent and routing before live calls.'),
'microsoft/azure-communication-callingserver-java':('Identify whether an old Java calling integration needs migration.','Read the deprecation note and supported successor. Inspect a sample dependency and calls, compare replacement APIs, and avoid adding the legacy SDK to a new app.'),
'microsoft/azure-communication-chat-java':('Create a test chat thread and read a receipt in Java.','Read thread, participant and token requirements. Use disposable users, send a sample message, verify delivery status, and inspect access boundaries.'),
'microsoft/azure-communication-common-java':('Share a test credential and identifier between Java Communication Services clients.','Read common utilities and token types. Construct a disposable client, inspect expiry and scope, and keep secrets out of logs.'),
'microsoft/azure-communication-sms-java':('Send one consented test SMS from a Java app.','Read phone-number and delivery-report setup. Use a number you control, preview the message and cost, send once, and inspect the delivery event.'),
'microsoft/azure-compute-batch-java':('Run several small independent calculations as a Java batch job.','Read pool and task configuration. Use a disposable account and tiny dataset, inspect estimated compute cost, verify outputs, and delete the pool.'),
'microsoft/azure-containerregistry-py':('List a test container image tag from Python.','Read registry authentication and client setup. Use read-only scope, inspect repository and digest, and confirm the exact target before a delete or push.'),
'microsoft/azure-cosmos-db-py':('Store a sample record from a Python FastAPI route.','Read container, partition key and request-unit guidance. Use a disposable database, create and read one item, inspect error handling and cost.'),
'microsoft/azure-cosmos-java':('Query a sample globally distributed Cosmos DB container in Java.','Read Java SDK and consistency settings. Use a test account, create a small partitioned dataset, inspect query RU and region behavior.'),
'microsoft/azure-cosmos-py':('Read a sample document from Cosmos DB NoSQL in Python.','Read client and partition key examples. Use a disposable item, fetch by ID and partition, then verify missing-item and rate-limit behavior.'),
'microsoft/azure-cosmos-rust':('Query a test Cosmos DB item from Rust.','Read Rust client and auth prerequisites. Use a disposable container, request one item with its partition key, inspect serialization and errors.'),
'microsoft/azure-cosmos-ts':('Create and retrieve a test document in a TypeScript service.','Read Cosmos DB TypeScript CRUD and partition examples. Use a disposable database, compare returned ID and fields, and check RU consumption.'),
'microsoft/azure-data-tables-java':('Store a small key-value record in Java Table Storage.','Read entity partition and row key rules. Use a disposable table, insert and retrieve one record, and verify update and missing-key behavior.'),
'microsoft/azure-data-tables-py':('Query a few test entities in Python Table Storage.','Read Python client and filter syntax. Use a disposable partition, request a narrow range, inspect property types, and clean up sample data.'),
'microsoft/azure-eventgrid-dotnet':('Publish one test event from a .NET app to an Event Grid topic.','Read topic authentication and event schema. Use a disposable subscriber, send a sample payload, and verify delivery and retry behavior.'),
'microsoft/azure-eventgrid-java':('Route a sample Java event to a test handler.','Read Event Grid publisher and subscription setup. Send a fictional event, inspect the handler request and delivery attempts, and check duplicate handling.'),
'microsoft/azure-eventgrid-py':('Publish a sample order event from Python.','Read event schema and credential setup. Use a disposable topic and endpoint, send one non-sensitive event, and verify it is received once or deduplicated.'),
'microsoft/azure-eventhub-dotnet':('Read a short stream of sensor events in .NET.','Read Event Hubs producer, consumer group and checkpoint examples. Use a test hub, send a few records, verify order and partition IDs, and clean up.'),
'microsoft/azure-eventhub-java':('Process a few telemetry events from Java.','Read batch publishing and partition guidance. Use a disposable hub, inspect offsets and checkpoint behavior, and confirm no events are silently skipped.'),
'microsoft/azure-eventhub-py':('Stream sample fan sensor readings into Python.','Read async producer and consumer examples. Use a test hub, send a small batch, compare received payloads and timestamps, and check retry behavior.'),
'microsoft/azure-eventhub-rust':('Consume a test Event Hubs partition from Rust.','Read Rust client and identity setup. Use a disposable stream, inspect offsets and deserialization, and verify reconnect behavior.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0600-0624.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

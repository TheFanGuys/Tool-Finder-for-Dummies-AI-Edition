"""Individual examples and first steps for Agent skills 625–649."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'microsoft/azure-eventhub-ts':('Send a few sample device events from a TypeScript service.','Read Event Hubs producer and batch limits. Use a test hub, verify partition and received payloads, and inspect errors and checkpointing.'),
'microsoft/azure-identity-dotnet':('Use a managed identity to call a test Azure service from .NET.','Read credential chain and token scope. Use a disposable app, inspect the selected identity, and verify least-privilege access without logging tokens.'),
'microsoft/azure-identity-java':('Authenticate a Java test app with Microsoft Entra ID.','Read Java credential options. Choose a development or workload identity, request a token for one scope, and check expiry and failure behavior.'),
'microsoft/azure-identity-py':('Connect a Python test script to an Azure resource without a hard-coded secret.','Read DefaultAzureCredential and environment order. Inspect which identity is selected, test one read-only request, and keep tokens out of output.'),
'microsoft/azure-identity-rust':('Acquire a scoped Azure token from a Rust test client.','Read supported Rust credentials and async setup. Use a disposable resource, verify token audience and errors, and avoid printing the token.'),
'microsoft/azure-identity-ts':('Use a TypeScript server identity for a test Azure API call.','Read @azure/identity credential chain. Confirm the selected account and tenant, request minimum scope, and handle unavailable credentials.'),
'microsoft/azure-keyvault-certificates-rust':('List a test Key Vault certificate version from Rust.','Read certificate client and identity requirements. Use read-only access to a disposable vault, inspect expiry and version, and avoid exporting private material.'),
'microsoft/azure-keyvault-keys-rust':('Inspect metadata for a test cryptographic key in Rust.','Read key client and access policies. Query a disposable key version, check algorithm and expiry, and do not expose key material.'),
'microsoft/azure-keyvault-keys-ts':('Rotate a test key after checking its current version.','Read key-management and permission rules. Use a disposable vault, list versions first, review dependent apps, then test rotation and rollback.'),
'microsoft/azure-keyvault-py':('Retrieve a non-sensitive test secret from Python Key Vault.','Read secret, key and certificate client differences. Use least-privilege test access, verify version and expiry, and redact values from logs.'),
'microsoft/azure-keyvault-secrets-rust':('Read metadata for a Rust app’s test secret.','Read SecretClient and credential setup. Use a disposable vault, inspect name and version, and avoid printing the actual secret.'),
'microsoft/azure-keyvault-secrets-ts':('Read one versioned test secret in a TypeScript backend.','Read secret client and identity setup. Confirm vault and secret name, fetch with limited scope, and verify no value reaches client-side code.'),
'microsoft/azure-maps-search-dotnet':('Geocode a sample public address from a .NET app.','Read Azure Maps search and credential setup. Query a non-sensitive location, inspect coordinates and confidence, and compare the result on a map.'),
'microsoft/azure-messaging-webpubsub-java':('Broadcast a sample update to two WebSocket clients in Java.','Read service and client token setup. Use a disposable hub, send one test message, verify recipients, and inspect disconnect handling.'),
'microsoft/azure-messaging-webpubsubservice-py':('Send a test notification to a Web PubSub group from Python.','Read group and service client methods. Use a disposable hub, add two test clients, send a short payload, and confirm delivery and access.'),
'microsoft/azure-mgmt-apicenter-dotnet':('List a test API inventory through .NET.','Read Azure API Center management scopes. Query one disposable project, inspect API versions and owners, and review governance data before edits.'),
'microsoft/azure-mgmt-apicenter-py':('Find an outdated API entry in a Python inventory script.','Read management client and resource IDs. Use a test API Center, list versions read-only, and confirm metadata against actual service docs.'),
'microsoft/azure-mgmt-apimanagement-dotnet':('Inspect a test API Management service from .NET.','Read ARM management model and subscription scope. List APIs and policies in a disposable service, and review target resource ID before mutation.'),
'microsoft/azure-mgmt-apimanagement-py':('List API Management operations from a Python test script.','Read service administration and credential setup. Use read-only scope, inspect operation and revision IDs, and avoid changing live policies.'),
'microsoft/azure-mgmt-applicationinsights-dotnet':('Inspect Application Insights settings for a test service.','Read management resource and telemetry configuration. Query a disposable component, check sampling and retention, and review cost before changes.'),
'microsoft/azure-mgmt-arizeaiobservabilityeval-dotnet':('Explore an Arize AI observability resource in a test Azure subscription.','Read the management SDK resource shape and prerequisite provider. Use read-only access, inspect deployment and region, and confirm costs before provisioning.'),
'microsoft/azure-mgmt-botservice-dotnet':('Inspect a test Azure Bot Service channel from .NET.','Read ARM provisioning and channel settings. Query a disposable bot, verify endpoint and identity, and review access before enabling a public channel.'),
'microsoft/azure-mgmt-botservice-py':('List a test bot’s Azure resource configuration with Python.','Read Bot Service management operations. Confirm subscription and bot name, inspect channel and endpoint read-only, and check authentication before changes.'),
'microsoft/azure-mgmt-fabric-dotnet':('Check capacity state for a test Microsoft Fabric resource in .NET.','Read Fabric management model and permissions. Query a disposable capacity, inspect SKU and region, and estimate charges before resizing.'),
'microsoft/azure-mgmt-fabric-py':('List Fabric capacities in a test subscription from Python.','Read management client and resource IDs. Use read-only access, verify SKU and state, and review cost before any create or delete.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0625-0649.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

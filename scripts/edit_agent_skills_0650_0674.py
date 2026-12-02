"""Source-specific examples and steps for Agent skills 650–674."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'microsoft/azure-mgmt-mongodbatlas-dotnet':('Inspect an Azure Marketplace MongoDB Atlas organization resource in a .NET administration tool.','Read the ARM organization scope and Azure.ResourceManager.MongoDBAtlas setup. List a test organization first; use Atlas APIs separately for clusters or databases.'),
'microsoft/azure-mgmt-weightsandbiases-dotnet':('Inspect a test Weights & Biases experiment tracking instance provisioned through Azure Marketplace.','Read the preview SDK installation and Azure identity requirements. List an instance and its SSO settings, then check pricing before provisioning.'),
'microsoft/azure-microsoft-playwright-testing-ts':('Run a small browser test suite against a preview site using Azure Playwright Testing.','Read the TypeScript service configuration. Connect a test workspace, run one Playwright test, inspect the report and verify workspace charges.'),
'microsoft/azure-monitor-ingestion-java':('Send a sample custom application event to an Azure Monitor log table from Java.','Read data collection endpoint, rule and stream schema. Use a test table, submit a minimal record and query it back to verify mapping.'),
'microsoft/azure-monitor-ingestion-py':('Ingest a sample Python agent trace into a custom Azure Monitor table.','Read the data collection rule and Logs Ingestion client. Send a redacted test record, query the table and check schema and ingestion errors.'),
'microsoft/azure-monitor-opentelemetry-exporter-java':('Export traces from a Java agent service to Application Insights.','Read exporter dependency and connection string setup. Emit a test span without secrets, inspect it in the portal and check sampling.'),
'microsoft/azure-monitor-opentelemetry-exporter-py':('Export Python agent spans and metrics to Application Insights.','Read exporter and OpenTelemetry provider setup. Emit a named test span, confirm correlation in the portal and redact sensitive attributes.'),
'microsoft/azure-monitor-opentelemetry-py':('Add Application Insights telemetry to a Python API that calls an AI model.','Read the one-line configure_azure_monitor setup and sampling options. Make one test request, inspect the trace and remove prompt secrets from telemetry.'),
'microsoft/azure-monitor-opentelemetry-ts':('Trace a TypeScript agent request through its model and tool calls.','Read Azure Monitor OpenTelemetry initialization and supported instrumentation. Send a test request, inspect spans and verify sensitive input is excluded.'),
'microsoft/azure-monitor-query-java':('Query error logs for a Java agent service during a failed request.','Read the LogsQueryClient and credential scope. Query a short interval in a test workspace, check the returned columns and handle partial results.'),
'microsoft/azure-monitor-query-py':('Fetch recent model-call latency metrics from Azure Monitor in Python.','Read LogsQueryClient and MetricsQueryClient examples. Use a bounded test time range, inspect units and missing data, and keep workspace IDs scoped.'),
'microsoft/azure-postgres-ts':('Connect a TypeScript AI application to an Azure PostgreSQL Flexible Server.','Read TLS, credential and connection-pooling setup. Connect to a test database, run a parameterized read query and verify role permissions.'),
'microsoft/azure-resource-manager-cosmosdb-dotnet':('Inspect throughput and region settings for a test Cosmos DB account serving an AI app.','Read the .NET ARM resource hierarchy and identity permissions. List account settings read-only and estimate cost before changing capacity.'),
'microsoft/azure-resource-manager-durabletask-dotnet':('Inspect a Durable Task Scheduler used for long-running agent jobs.','Read the ARM scheduler resource model. List a test scheduler and task hub, verify identity and region, then review pricing before creation.'),
'microsoft/azure-resource-manager-mysql-dotnet':('Inspect an Azure MySQL Flexible Server used by an app.','Read the .NET ARM server resource and subscription scope. List a disposable server, check SKU, backups and networking before any change.'),
'microsoft/azure-resource-manager-playwright-dotnet':('List an Azure Playwright Testing workspace from a .NET admin utility.','Read the ARM workspace resource model. Query a test workspace and its location, then use the separate test runner to execute browser tests.'),
'microsoft/azure-resource-manager-postgresql-dotnet':('Review a test PostgreSQL Flexible Server configuration in .NET.','Read the ARM server and database hierarchy. Check compute, storage, backups and firewall settings read-only before provisioning.'),
'microsoft/azure-resource-manager-redis-dotnet':('Inspect a Redis cache backing an AI app’s short-lived state.','Read the ARM cache resource and supported SKUs. Query a test instance, check region and network restrictions, and estimate charges before resizing.'),
'microsoft/azure-resource-manager-sql-dotnet':('List Azure SQL databases used by a test AI application.','Read the server/database ARM hierarchy. Inspect SKU, region and access settings with read-only scope before changing a resource.'),
'microsoft/azure-search-documents-dotnet':('Search a small .NET document index using a vector query and keyword fallback.','Read SearchClient indexing and vector field setup. Index a few permitted documents, compare text and hybrid results and inspect semantic ranking costs.'),
'microsoft/azure-search-documents-py':('Build a Python retrieval test over a few support documents.','Read index schema, vector dimensions and SearchClient query examples. Upload sample documents, run text and hybrid searches and inspect citations manually.'),
'microsoft/azure-search-documents-ts':('Show hybrid search results in a TypeScript AI assistant.','Read index and vector query configuration. Index a small test set, compare lexical, vector and semantic results and verify source identifiers.'),
'microsoft/azure-security-keyvault-keys-dotnet':('Inspect a test Key Vault signing key from a .NET backend.','Read KeyClient identity and key permissions. List key metadata and versions in a disposable vault; keep private material and tokens out of logs.'),
'microsoft/azure-security-keyvault-keys-java':('Verify a Java service can sign with a test Key Vault key.','Read KeyClient and CryptographyClient roles. Use a disposable key, sign a small test payload and verify it without exporting private material.'),
'microsoft/azure-security-keyvault-secrets-java':('Load a test API credential into a Java server from Key Vault.','Read SecretClient and DefaultAzureCredential setup. Fetch a versioned test secret server-side, verify access and redact the value from logs.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0650-0674.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

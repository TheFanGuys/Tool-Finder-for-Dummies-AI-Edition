"""Source-specific examples and steps for Agent skills 675–699."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'microsoft/azure-servicebus-dotnet':('Queue a document-processing job for a .NET AI worker.','Read Service Bus sender, processor and session examples. Use a test queue, send one job, confirm completion and inspect dead-letter handling.'),
'microsoft/azure-servicebus-py':('Distribute a batch of Python transcription jobs through Service Bus.','Read queue and receiver lock semantics. Send a test message, process it once, complete it and verify retry and dead-letter behavior.'),
'microsoft/azure-servicebus-ts':('Send a TypeScript AI summarization request to a worker queue.','Read @azure/service-bus sender and processor APIs. Use a test namespace, receive a message, acknowledge it and check duplicate handling.'),
'microsoft/azure-speech-to-text-rest-py':('Transcribe a short voice command for an assistant with Python.','Read the REST endpoint, audio format and 60-second limit. Submit a consented sample, inspect recognized text and handle silence and errors.'),
'microsoft/azure-storage-blob-java':('Store a permitted training document for a Java retrieval pipeline.','Read BlobClient upload and identity setup. Upload a small test file to a private container, download it and verify access and content.'),
'microsoft/azure-storage-blob-py':('Save AI-generated report files in a private Python Blob container.','Read container and BlobClient examples. Upload one sample, list it, download it and check permissions and retention.'),
'microsoft/azure-storage-blob-rust':('Upload a test inference artifact with a Rust service.','Read Rust Blob client authentication and async setup. Use a private test container, verify checksum on download and limit write access.'),
'microsoft/azure-storage-blob-ts':('Upload a user-approved image for an AI workflow from a TypeScript backend.','Read @azure/storage-blob identity and block upload. Use a private test container, verify content type and access and download the original.'),
'microsoft/azure-storage-file-datalake-py':('Organize batch AI input and output files by project in Data Lake Storage Gen2.','Read filesystem, directory and file clients. Write a small test file, list its path and verify hierarchical permissions and retrieval.'),
'microsoft/azure-storage-file-share-py':('Share a test model artifact with a Python worker using Azure Files.','Read ShareFileClient and directory operations. Upload a small file, retrieve it from a second worker and verify access controls.'),
'microsoft/azure-storage-file-share-ts':('Place a test AI workflow output in an Azure Files share from TypeScript.','Read share, directory and file client examples. Upload a sample, download it and inspect size and permissions.'),
'microsoft/azure-storage-queue-py':('Queue a lightweight image-analysis task for a Python worker.','Read send, receive, visibility timeout and delete operations. Process one test message and verify retries and poison-message handling.'),
'microsoft/azure-storage-queue-ts':('Send a TypeScript classification job to Azure Queue Storage.','Read @azure/storage-queue client setup. Receive one test message, delete it after success and inspect visibility timeout on failure.'),
'microsoft/azure-web-pubsub-ts':('Stream progress from an AI generation job to a browser.','Read service and client WebSocket authentication. Send test progress to a disposable hub, check recipient access and reconnect behavior.'),
'microsoft/entra-agent-id':('Give each test AI agent instance a distinct Microsoft Entra identity.','Read blueprint, principal and Graph permissions. Provision a test identity, request a narrowly scoped token and confirm audit and revocation paths.'),
'microsoft/fastapi-router-py':('Expose a document summarization endpoint through a FastAPI router.','Read router, request model and dependency examples. Add a small authenticated test route, validate error responses and keep model credentials server-side.'),
'microsoft/frontend-ui-dark-ts':('Prototype a dark React interface for an AI assistant dashboard.','Read Tailwind theme and animation patterns. Build one responsive chat/status view, check contrast and motion preferences on a phone.'),
'microsoft/m365-agents-dotnet':('Build a .NET agent that answers a test Teams message.','Read AgentApplication routing and ASP.NET Core hosting. Connect a test channel, respond to one message and verify tenant permissions.'),
'microsoft/m365-agents-py':('Create a Python M365 agent that handles one test Copilot Studio request.','Read aiohttp hosting and activity handlers. Configure a test identity, return a sample response and inspect authentication and logs.'),
'microsoft/m365-agents-ts':('Create a TypeScript agent that replies in a test Teams channel.','Read AgentApplication and channel configuration. Register a test bot, handle one message and verify identity and conversation state.'),
'microsoft/microsoft-azure-webjobs-extensions-authentication-events-dotnet':('Add a test Entra sign-in event handler that evaluates an agent access claim.','Read Azure Functions authentication-event triggers and response contract. Run a test event, verify the returned claim and audit failures before deployment.'),
'microsoft/pydantic-models-py':('Validate structured output from a Python AI extraction endpoint.','Read Base, Create, Update and Response model variants. Define a small schema, reject malformed sample output and check serialization.'),
'microsoft/react-flow-node-ts':('Draw a custom node for an AI workflow editor.','Read React Flow handles and TypeScript props. Build a test model-call node, connect two steps and verify state persistence and keyboard access.'),
'microsoft/zustand-store-ts':('Keep a React agent workflow editor’s node and selection state consistent.','Read store/action separation and subscribeWithSelector examples. Add a small test store, update a node and verify subscriptions and reset behavior.'),
'mims-harvard/ToolUniverse':('Ask an AI research agent to retrieve a cited biomedical fact using ToolUniverse.','Open the repository skills directory and choose one research skill. Read its setup and data-source limits, try a narrow test question and verify the original scientific source.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0675-0699.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

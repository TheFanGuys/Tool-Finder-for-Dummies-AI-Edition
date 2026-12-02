"""Individual examples and first steps for Agent skills 575–599."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'microsoft/agent-framework-azure-ai-py':('Host a small Python agent in an Azure AI test project.','Read hosted-agent architecture and identity. Create a disposable agent with one read-only tool, inspect traces and permissions, and remove the test resource.'),
'microsoft/azure-ai-anomalydetector-java':('Find an outlier in a sample Java time-series application.','Read Maven package and endpoint setup. Send a tiny known series, compare flagged points with the input, and inspect confidence and errors.'),
'microsoft/azure-ai-contentsafety-java':('Screen a sample text message in Java before display.','Read Java SDK installation and category thresholds. Use non-sensitive test phrases, inspect severity scores and false positives, and avoid blocking solely on one sample.'),
'microsoft/azure-ai-contentsafety-py':('Check a sample image with a Python content-safety client.','Install the documented azure-ai-contentsafety package in a test environment. Send a rights-cleared image, inspect categories and severity, and test an edge case.'),
'microsoft/azure-ai-contentsafety-ts':('Add a content check to a TypeScript test API.','Read the REST SDK and identity packages. Send a non-sensitive sample text, handle the returned categories, and verify failure behavior before enabling moderation.'),
'microsoft/azure-ai-contentunderstanding-py':('Extract structured fields from a sample document and image.','Read Python SDK installation and analyzer setup. Use a fictional file, inspect field confidence and source spans, and compare values with the original.'),
'microsoft/azure-ai-document-intelligence-dotnet':('Read a table from a sample invoice in a .NET app.','Read Azure.AI.DocumentIntelligence version and model options. Analyze a fictional PDF, inspect row and cell bounds, and compare totals to the source.'),
'microsoft/azure-ai-document-intelligence-ts':('Extract text and layout from a test PDF in TypeScript.','Read the REST SDK install and authentication. Submit a small fictional document, wait for the operation, and inspect page and table coordinates.'),
'microsoft/azure-ai-formrecognizer-java':('Extract key-value pairs from a sample form in Java.','Verify the current Java Document Intelligence package as the guide says. Run a fictional form, inspect returned fields and confidence, and compare with the original image.'),
'microsoft/azure-ai-ml-py':('Submit a small Python training job to an Azure ML test workspace.','Install azure-ai-ml and inspect workspace and compute costs. Use a tiny public dataset, run one job, verify metrics and clean up compute.'),
'microsoft/azure-ai-openai-dotnet':('Call an Azure-hosted text model from a .NET test app.','Read Azure.AI.OpenAI package and endpoint setup. Send a non-sensitive prompt, inspect model deployment and usage, and handle timeouts and errors.'),
'microsoft/azure-ai-projects-dotnet':('List agents in a test AI Foundry project from .NET.','Read Azure.AI.Projects authentication and versioned-agent support. Use read-only project access, inspect IDs and tool settings, and avoid updating a live agent.'),
'microsoft/azure-ai-projects-java':('Retrieve project metadata in a Java AI Foundry app.','Read Maven package and credential setup. Connect to a disposable project, list a resource, and verify region and permissions.'),
'microsoft/azure-ai-projects-py':('Create a small test agent through the Python Foundry SDK.','Install azure-ai-projects and azure-identity. Use a disposable project, give the agent no write tools, inspect its response and trace, and remove it afterward.'),
'microsoft/azure-ai-projects-ts':('List a test Foundry project’s connections in TypeScript.','Install @azure/ai-projects and @azure/identity. Authenticate with limited scope, inspect returned connection names, and check error handling without exposing credentials.'),
'microsoft/azure-ai-textanalytics-py':('Find key phrases in a short sample customer comment.','Install azure-ai-textanalytics and configure a test endpoint. Send fictional text, inspect language and phrase results, and compare them with the original.'),
'microsoft/azure-ai-transcription-py':('Transcribe a short rights-cleared audio clip in Python.','Install azure-ai-transcription and read audio format requirements. Send a test recording, compare words and timestamps with the audio, and inspect privacy settings.'),
'microsoft/azure-ai-translation-document-py':('Translate a short sample DOCX while preserving its layout.','Install azure-ai-translation-document and configure test storage. Translate a rights-cleared document, compare terms and tables with the original, and inspect the output.'),
'microsoft/azure-ai-translation-text-py':('Translate a few interface strings from English to Spanish in Python.','Install azure-ai-translation-text. Send a small test list, inspect language detection and placeholders, and have a fluent speaker review important copy.'),
'microsoft/azure-ai-translation-ts':('Translate a test paragraph in a TypeScript web service.','Read text versus document package options. Use a server-side test key, send a short non-sensitive input, check response language and error behavior.'),
'microsoft/azure-ai-vision-imageanalysis-java':('Detect objects in a sample product photo using Java.','Read Maven dependency and model features. Analyze a rights-cleared image, inspect bounding boxes and captions, and compare results to the picture.'),
'microsoft/azure-ai-vision-imageanalysis-py':('Read printed text from a test image in Python.','Install azure-ai-vision-imageanalysis. Submit a rights-cleared image, compare OCR text and location with the original, and handle low-confidence output.'),
'microsoft/azure-ai-voicelive-dotnet':('Prototype a short bidirectional voice exchange in .NET.','Read VoiceLive package and audio session requirements. Use a non-sensitive test phrase, inspect turn-taking and latency, and close the connection cleanly.'),
'microsoft/azure-ai-voicelive-java':('Stream a short voice input and response in a Java test client.','Read Java SDK dependency and streaming configuration. Try a disposable session, check audio format and interruptions, and inspect usage.'),
'microsoft/azure-ai-voicelive-py':('Test real-time spoken interaction from a Python client.','Install azure-ai-voicelive with aiohttp and identity packages. Use a short sample recording, inspect event order and latency, and release the session.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0575-0599.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

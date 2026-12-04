"""Put Build cards in their working categories and explain each retained tool."""
import json, re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
p = root / 'classic.html'
h = p.read_text()
m = re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)', h, re.S)
rows = json.loads(m.group(2))
original = [r for r in rows if r['category'] == 'Build']
assert len(original) == 121

move = {
 'No-code / low-code': '''Zapier Make n8n Zapier AI Dify Flowise Langflow Gumloop''',
 'Agent skills': '''Anthropic Agent Skills|Supabase Agent Skills|Cloudflare Skills|HashiCorp Agent Skills|Trail of Bits Skills|ClickHouse Agent Skills|Remotion Skills|Claude Plugins Official|Agent Skills Specification|Superpowers|Matt Pocock Skills|Addy Osmani Agent Skills''',
 'AI agents': '''CrewAI|Mastra|Lindy|Relevance AI|Browser Use|OpenShell|OpenHands|SWE-agent|Microsoft AutoGen|Hugging Face smolagents|Pydantic AI|Agno|Letta|OpenAI Agents SDK|Google Agent Development Kit|Composio|Stagehand|ScrapeGraphAI|Integuru|Agent Fuse''',
 'AI tools & LLM apps': '''Copy.ai|PocketWebTools|Hugging Face|Google AI Studio''',
 'Dev tools, APIs & lists': '''OpenRouter|Replicate|fal.ai|Together AI|Sentry|Supabase|Cloudflare Workers|Cloudflare Pages|Netlify|GitHub Pages|MCP official docs|MCP servers directory|Browserbase|Firecrawl|Apify|Chrome DevTools MCP|Awesome AI Gateway|Claude Quickstarts''',
 'Data': '''Observable Framework|DuckDB''',
 'JavaScript': '''Pyodide|Transformers.js''',
 'Claude Code (agents, commands, hooks)': '''Claude Code Playground|Launch Your Agent''',
 'MCP servers': '''Blender MCP''',
}
move['No-code / low-code'] = 'Zapier|Make|n8n|Zapier AI|Dify|Flowise|Langflow|Gumloop'
remove = set('''Playwright|Lighthouse|web-vitals|Sharp|Vite|axe-core|Roo Code (archived)|PostHog|Astro|Eleventy|SQLite|WebAIM WAVE|MDN Web Docs|Can I Use|WebPageTest|PageSpeed Insights|GitHub Actions|Lychee|mitmproxy|HTTP Toolkit|mitmproxy2swagger|Bruno|OpenAPI Generator|Awesome Python|Awesome Docker|Awesome Stacks|Awesome Zaps|Archify'''.split('|'))
mapping = {name:category for category,names in move.items() for name in names.split('|')}
assert not (remove & mapping.keys())

steps = {
 'Lovable':'Describe one small app with a form and saved entries; test the generated flow before publishing.',
 'Bolt.new':'Prompt for a one-page prototype, inspect its files, and run the preview before editing.',
 'Cursor':'Open a test repository, ask about one function, then review a small proposed code change.',
 'Windsurf':'Open a sample project, ask its assistant to trace a bug, and inspect the diff before accepting.',
 'Replit':'Start a small web project in the browser, ask its AI helper for one feature, and run the preview.',
 'Framer':'Use its AI site draft for a landing page, replace sample copy, and inspect mobile layout.',
 'v0 by Vercel':'Describe a single interface screen, preview the generated components, and refine the controls.',
 'Devin':'Read its engineering workflow and trial access terms, then assign a small issue in a test repository.',
 'Claude Code':'Open a project folder, ask for an explanation of one file, and review a proposed edit.',
 'Cline':'Install its editor extension, connect a supported model, and review a small suggested patch.',
 'OpenCode':'Read its installation guide, open a sample repository, and ask it to explain one module.',
 'Kilo Code':'Choose an editor or CLI setup, connect a model, and test one small code change.',
 'Continue':'Add the editor extension, select a model, and ask a question about a test file.',
 'Aider':'Install the CLI, open a Git test project, and ask for a one-file change before inspecting the commit.',
 'Codex by OpenAI':'Choose its app, CLI, or editor route and give it a small issue in a test repository.',
 'GitHub Copilot':'Open its setup page, enable it in your editor, and inspect one suggested completion.',
 'Sourcegraph Cody':'Read the current Cody setup guide, connect a codebase, and ask where a function is used.',
 'CodeRabbit':'Connect a test repository and inspect its comments on a small pull request.',
 'Qodo Merge':'Set it up on a test pull request and check whether its review finds a real issue.',
 'LangChain':'Follow the first model-call tutorial, then add a small retrieval example if needed.',
 'LangGraph':'Run its quickstart with two steps, then inspect how state passes between them.',
 'LlamaIndex':'Use the starter example to load a few local documents and ask a sourced question.',
 'Haystack':'Follow the tutorial to index a short document and inspect the retrieved passage.',
 'DSPy':'Run an introductory program with a small example set, then compare outputs before and after optimization.',
}
descriptions = {
 'Lovable':'An online AI app builder: describe screens and behavior in plain language, then edit and publish the generated web app.',
 'Bolt.new':'A browser coding workspace that creates and runs a web app from a written request; inspect the generated files before deployment.',
 'Cursor':'A desktop code editor with an AI assistant that can read project files, propose changes, and run coding tasks.',
 'Windsurf':'A desktop development editor whose AI assistant can navigate a repository and propose coordinated file changes.',
 'Replit':'An online coding workspace with AI help, a live app preview, and hosting for projects built in the browser.',
 'Framer':'A visual website builder with AI drafting; best suited to web pages and portfolios, rather than an offline static app.',
 'v0 by Vercel':'A prompt-based interface builder that generates editable web components and app screens with a preview.',
 'Devin':'An AI software engineering service that can take a scoped coding task and return changes for human review.',
 'Claude Code':'Anthropic’s coding assistant for working through a project repository, explaining files, editing code, and running checks.',
 'Cline':'An open-source coding agent in a desktop editor that asks before using tools or changing project files.',
 'OpenCode':'An open-source coding agent for the terminal or editor, with model options and access to project files.',
 'Kilo Code':'An AI coding assistant available in an editor and command line for planning and modifying a project.',
 'Continue':'An open-source AI coding assistant for editors; you choose a supported local or hosted model for chat and edits.',
 'Aider':'A terminal coding assistant that edits files in a Git repository and makes changes easy to inspect.',
 'Codex by OpenAI':'OpenAI’s coding agent for reading a repository, making edits, running checks, and showing the proposed result.',
 'GitHub Copilot':'AI coding help in editors and GitHub, including suggestions, explanations, and coding workflows.',
 'Sourcegraph Cody':'A coding assistant that helps locate and explain code across a repository before changing it.',
 'CodeRabbit':'An AI reviewer for pull requests that comments on code changes and possible problems for a person to verify.',
 'Qodo Merge':'An AI pull-request review tool that looks for code risks and suggests changes for a human reviewer.',
 'LangChain':'A developer library for connecting language models, tools, and retrieved information into an application.',
 'LangGraph':'A developer framework for building AI workflows with steps, state, and pause or review points.',
 'LlamaIndex':'A developer framework for loading documents, finding relevant passages, and building question-answering apps.',
 'Haystack':'An open-source developer framework for search and document-grounded AI pipelines.',
 'DSPy':'A Python framework for defining AI tasks as programs and tuning prompts against examples.',
}

retained=[]; moved=[]; removed=[]
for r in original:
 name=r['name']
 if name in remove:
  removed.append(name)
 elif name in mapping:
  r['category']=mapping[name];moved.append((name,r['category']))
 else:
  assert name in steps, f'Unclassified Build entry: {name}'
  r['description']=descriptions[name]
  r['firstStep']=steps[name]
  r['beginnerUse']=r.get('use','')
  r['previousPreview']=r.get('preview','')
  r['preview']='assets/build-pages/'+re.sub('[^a-z0-9]+','-',name.lower()).strip('-')+'.webp'
  retained.append(r)
assert len(retained)+len(moved)+len(removed)==121
rows=[r for r in rows if r['name'] not in remove or r not in original]
h=h[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+h[m.end(2):]
h=h.replace("r.category==='Video & audio'?r.description", "r.category==='Video & audio'||r.category==='Build'?r.description")
h=h.replace("r.category==='Video & audio')&&!r.imagePending", "r.category==='Video & audio'||r.category==='Build')&&!r.imagePending")
p.write_text(h)
(root/'audit/build-category.md').write_text('# Build category\n\nOriginal: 121. Retained: '+str(len(retained))+'. Moved: '+str(len(moved))+'. Removed generic, unrelated, or archived: '+str(len(removed))+'.\n\n## Moved\n\n'+ '\n'.join(f'- {name} → {cat}' for name,cat in moved)+'\n\n## Removed\n\n'+ '\n'.join(f'- {name}' for name in removed)+'\n\nSource screenshots and access checks are recorded in `build-captures.json`. Moved entries need their own category audit before they count as complete.\n')
print('Build:',len(retained),'moved:',len(moved),'removed:',len(removed))

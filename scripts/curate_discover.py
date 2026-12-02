"""Curate the first category: AI discovery directories and resource lists."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'index.html';html=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S);assert m
rows=json.loads(m.group(2));original=[r for r in rows if r['category']=='Discover'];assert len(original)==56
move={
'Fireflies.ai':'Research','Napkin AI':'Design','Humata':'Research','QuillBot':'Research','Grammarly':'Research','Jasper':'Research','Writesonic':'Research','Rytr':'Research','PocketWebTools':'Build','Google Flow':'Video & audio','Krea':'Design','Clipchamp':'Video & audio','Wan 2.2 source':'Video & audio','ComfyUI':'Design','Upscayl':'Design','Hugging Face':'Build','Hugging Face Datasets':'Data','OpenRouter':'Build','Replicate':'Build','fal.ai':'Build','Together AI':'Build','Hugging Face Trending Papers':'Research'}
remove={'Free AI tools for student essays','Today Tech Blog: best free AI tools','Falcon’s 100 agent skills guide','GitHub Awesome Lists','Awesome Lists','Lists of Lists','Awesome Awesomeness','Awesome Awesome','Ultimate Awesome','Awesome Index','Best-of Lists','Keebox','Awesome Self-Hosted'}
examples={
'The AI Library':('Choose one AI research tool from its directory, open the maker’s page, and compare its current free plan.','Find two tools for summarizing a long technical PDF.'),
'FreeAiVideo: tools':('Browse the listed video tools, open one maker’s site, and check the current export limits before trying a clip.','Find a video tool for a short narrated map animation.'),
'Free AI Tools':('Pick one video category and check the linked product’s current features and costs at its own site.','Compare two accessible text-to-video options.'),
'FindAIforWork launch page':('Follow the launch link to its actual directory, choose a work task, then verify the suggested tool at the maker’s website.','Find an AI assistant for writing a service proposal.'),
'Uncensored AI for your PC':('Read the device requirements for one local model, then verify the download at its original publisher before installing.','Find a private local assistant compatible with a modest laptop.'),
'OpenVibes: uncensored AI':('Select a model or local runner from the list, then check the original publisher’s license and hardware needs.','Compare two local image-generation setups.'),
'Hugging Face Spaces':('Search Spaces for a task, open a running demo, and check its creator and license before relying on it.','Try two public image-captioning demos on a harmless sample.'),
'Civitai':('Filter image models by a visual task and inspect their license, examples, and safety information before downloading.','Compare two illustration models for a fictional landscape.'),
'AI Tools Directory by Futurepedia':('Search a specific task, open one product profile, then verify its current plans on the product website.','Find a tool for transcribing a short meeting.'),
'There’s An AI For That':('Search in everyday words, open a promising entry, and check its maker’s page for current availability.','Find an AI tool to organize a pile of PDFs.'),
'Product Hunt AI':('Open the AI topic feed, choose a recent launch, then inspect the maker’s actual site and release date.','Discover an AI tool for drawing a quick interface mockup.'),
'Awesome Self-Hosted AI':('Browse the list by use case, open an individual project’s README, and check the machine requirements.','Find a local chatbot that can run without a hosted account.'),
'Awesome Machine Learning':('Open a language section, compare a listed framework at its own repository, and check its maintenance status.','Find a JavaScript machine-learning library for a browser demo.'),
'Game Dev Agent Skills':('Choose a game-development skill, read its source instructions, and test it on a disposable sample project.','Find an agent skill for reviewing a small game level.'),
'VoltAgent Agent Skills':('Browse the task sections, open one skill file, and read its permissions before adding it to an assistant.','Find a skill that helps an AI assistant test a web page.'),
'Nodegenie Agent Skills':('Choose one categorized skill, inspect its source and requirements, then try it on a small test.','Find a skill for organizing research notes.'),
'M-FYI Claude Skills':('Open a Claude skill’s own instructions and check required tools before installing it in a test project.','Find a skill that helps review a JavaScript project.'),
'Open Agent Craft Skills':('Read one listed skill file and its setup requirements before testing it on a sample task.','Find a skill for checking source citations.'),
'Ezeafk Agent Skills':('Browse the collection, read the complete skill instructions, and test one on a harmless example.','Find a skill to draft a simple product description.'),
'Yeasy Agent Skills':('Open one skill entry, check its author and dependencies, and run a small example.','Find an agent skill for summarizing a repository.'),
'Pbans Agent Skills':('Choose a knowledge-work skill, read its instructions and tool permissions, and try a sample document.','Find a skill for extracting action items from notes.'),
}
# Spaces and Civitai are searchable AI discovery hubs; retain in Discover.
for r in rows:
 if r['category']!='Discover':continue
 n=r['name']
 if n in move:r['category']=move[n]
 elif n in remove:continue
 else:
  assert n in examples,n
  r['firstStep'],r['use']=examples[n];r['beginnerUse']=r['use']
  r['plain']='A directory or collection to discover AI resources. Open the original maker page before choosing a tool; listings, costs and licenses can change.'
  r['preview']='assets/discover-pages/'+re.sub('[^a-z0-9]+','-',n.lower()).strip('-')+'.webp'
rows=[r for r in rows if r['name'] not in remove]
retained=[r for r in rows if r['category']=='Discover'];assert len(retained)==len(examples)==21
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):]
p.write_text(html)
(root/'audit/discover-category.md').write_text('# Discover category\n\nOriginal: 56 cards. Retained 21 focused AI directories and collections, moved 22 tools to their functional categories, removed 13 generic, weak or inaccessible lists. The 21 cards have specific discovery steps and example searches. Real project-page captures are produced separately.\n')

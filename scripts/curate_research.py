"""Put research sources in Research and give each a useful first action."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'classic.html';html=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S);rows=json.loads(m.group(2))
original=[r for r in rows if r['category']=='Research'];assert len(original)==74
move={}
for names,category in [
 (['Claude','Gemini','ChatGPT','Poe','Microsoft Copilot','DeepSeek','DeepL','QuillBot','Grammarly','Jasper','Writesonic','Rytr'],'AI tools & LLM apps'),
 (['Otter.ai','Fireflies.ai','Granola','Notion AI','Coda','Obsidian','Readwise'],'Productivity'),
 (['Manus'],'AI agents'),
 (['Hugging Face Skills','Knowledge Work Plugins'],'Agent skills'),
 (['Google AI Studio'],'Build'),
 (['OpenAI Cookbook','DeepLearning.AI Courses','fast.ai','Hugging Face Course','Prompt Engineering Interactive Tutorial','Free Programming Books'],'Learning'),
 (['Claude Prompting Best Practices'],'Prompts & instructions'),
 (['LangSmith','Arize Phoenix','Ragas','DeepEval','promptfoo','Weights & Biases','MLflow','OpenAI Evals'],'Dev tools, APIs & lists'),
]:
 for n in names:assert n not in move,n;move[n]=category
steps={
'Perplexity':('Ask a narrow question, open at least one cited source, and check whether it supports the answer.','Compare cited explanations of a research question.'),
'NotebookLM':('Add a source you may use, ask a question about it, and inspect the citation inside the original file.','Make a question-and-answer notebook for a few project PDFs.'),
'Genspark':('Describe one research task, inspect the steps it performs, and open the original sources before using its conclusion.','Outline a researched proposal with source links.'),
'Elicit':('Search a precise research question, open a paper result, and check the extracted claim in the paper.','Find studies about an installation or health question.'),
'SciSpace':('Open a paper and ask about one unfamiliar method, then read the passage the answer points to.','Understand a difficult research paper.'),
'Zotero':('Save one paper with its browser connector, check the title and DOI, then add a note.','Keep citations for a research report.'),
'Scholarcy':('Upload or open one paper, inspect its summary, and compare a claim with the original text.','Make a reading list of paper summaries.'),
'Consensus':('Search a specific scientific question, open the cited papers, and read their methods before concluding.','Compare studies on a claim.'),
'Humata':('Upload a non-sensitive sample PDF, ask one question, and inspect the cited page.','Ask questions of a technical manual.'),
'Scite':('Find a paper, open its citation context, and distinguish supporting from contrasting citations.','Check how later studies discuss a paper.'),
'Hugging Face Trending Papers':('Open a trending paper, read its abstract and linked full text, then check the date.','Watch a new AI research topic.'),
'Semantic Scholar':('Search an author or topic, open a paper, and follow its references or citations.','Build a bibliography for a topic.'),
'OpenAlex':('Search a work or author, inspect its metadata, and follow its source or DOI.','Find related scholarly works.'),
'Crossref':('Enter a title or DOI and compare the returned publication metadata with the cited work.','Correct a broken research citation.'),
'CORE':('Search a paper title, open an available full-text copy, and confirm its version and license.','Find an open copy of a paper.'),
'Unpaywall':('Look up a DOI and follow the legal open-access location when one is listed.','Read a paper without a paywall where available.'),
'ResearchRabbit':('Add one known paper, inspect its related-paper map, and verify the promising results.','Expand a reading list from a seed paper.'),
'Connected Papers':('Start from a known paper, inspect the graph, and open the originals of close neighbors.','Map related research approaches.'),
'Litmaps':('Add a paper to a map, follow connected citations, and save only works that fit your question.','Track a research field over time.'),
'Dimensions':('Search a topic, filter by year or publication type, then inspect each source record.','Compare publications and grants on a topic.'),
'Europe PMC':('Search a life-sciences topic, open a paper record, and use the linked full text when available.','Find biomedical papers with open text.'),
'PubMed':('Search a biomedical question, inspect the abstract and publication type, then follow the journal record.','Build a medical literature reading list.'),
'Internet Archive':('Search a known title, verify edition and rights, then open its text or media.','Find an older primary source for AI-assisted research.'),
'Project Gutenberg':('Find a public-domain title, verify the edition, and download a text format for permitted analysis.','Compare passages in historic books.'),
'Google Books':('Search a title or passage, inspect the edition, and use the available preview or scan.','Identify a historical quotation.'),
'Perseus Digital Library':('Open an ancient text, select a passage, and compare its original language and translation.','Research a classical place or person.'),
'Sefaria':('Open a text and its linked commentary, then verify the edition before quoting it.','Study a passage alongside related Jewish sources.'),
'STEP Bible':('Look up a verse, inspect the original-language links, and compare a translation.','Trace a biblical word in context.'),
'Bible Odyssey':('Search a biblical topic, read the article, and follow its author and references.','Find a scholarly introduction to a Bible place.'),
'Wikidata Query Service':('Try an example SPARQL query, inspect the returned items, then adapt one filter.','Gather structured place identifiers for a map.'),
'Google Dataset Search':('Search a precise dataset topic, then verify the publisher, date, and download terms.','Find population data for a visualization.'),
'Stanford HELM':('Open a model evaluation, inspect its benchmark and scoring method, then compare models.','Compare model performance on a specific test.'),
'Artificial Analysis':('Choose a model comparison, read what the metric measures, and check the model version and pricing date.','Compare model speed and cost.'),
'LMArena':('Inspect the leaderboard method and model versions, then try a blind side-by-side prompt.','Compare two model answers to the same question.'),
'Awesome Memory for Agents':('Open the paper list, choose one memory method, and read the original paper and its date.','Explore how AI agents remember prior tasks.'),
'Awesome Vision World Model':('Choose a paper by topic, read its abstract and linked source, then compare its demonstration.','Find research on video world models.'),
}
for r in original:
 n=r['name']
 if n in move:r['category']=move[n];continue
 assert n in steps,n
 r['firstStep'],r['use']=steps[n];r['beginnerUse']=r['use']
 r['plain']='Use this source for a specific question. Check the original document, dataset, or cited page before relying on an AI summary.'
 r['preview']='assets/research-pages/'+re.sub('[^a-z0-9]+','-',n.lower()).strip('-')+'.webp'
remaining=[r for r in rows if r['category']=='Research'];assert len(remaining)==len(steps)==36
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):];p.write_text(html)
(root/'audit/research-category.md').write_text('# Research category\n\nOriginal: 74 cards. Retained 36 research sources and AI research tools; moved 38 general assistants, writing tools, note-taking apps, courses, and developer evaluation tools to their functional categories. Each retained card has a specific first action and example use. Capture results are logged separately.\n')

# Re-run after restoring readable catalog.

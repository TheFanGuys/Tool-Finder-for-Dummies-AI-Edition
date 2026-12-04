"""Final editorial pass for the 36 Research cards."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / 'classic.html'
html = path.read_text()
match = re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)', html, re.S)
rows = json.loads(match.group(2))
plain = {
    'Perplexity': 'Ask a web question and see links to the pages behind its answer.',
    'NotebookLM': 'Bring your own documents and ask questions grounded in those files.',
    'Genspark': 'Give an AI agent a research task and review the sources and documents it produces.',
    'Elicit': 'Find scientific papers and pull out details relevant to a research question.',
    'SciSpace': 'Search research papers and get help understanding a difficult section.',
    'Zotero': 'Save papers and book details in one place while you build a cited report.',
    'Scholarcy': 'Turn a long academic paper into a short summary and key points for checking.',
    'Consensus': 'Search published studies for evidence about a specific question.',
    'Humata': 'Upload a document and ask questions about its contents and cited pages.',
    'Scite': 'See the context in which later papers cite a study, including disagreements.',
    'Hugging Face Trending Papers': 'Browse newly popular AI papers with links to the original research.',
    'Semantic Scholar': 'Find scholarly papers and follow the works they cite and the works citing them.',
    'OpenAlex': 'Look up scholarly works, authors, and publication details in an open catalog.',
    'Crossref': 'Check a book or paper citation against its registered DOI and publication details.',
    'CORE': 'Search for papers that have an openly available full-text copy.',
    'Unpaywall': 'Use a paper DOI to locate a legal free copy when one exists.',
    'ResearchRabbit': 'Start with a known paper and discover related papers on a visual map.',
    'Connected Papers': 'Explore a graph of papers related by their research content.',
    'Litmaps': 'Build a citation map and watch for new papers connected to your topic.',
    'Dimensions': 'Search research publications and grants, then narrow the results by date or type.',
    'Europe PMC': 'Search life-sciences research, including links to available full text.',
    'PubMed': 'Search the index of medical and biological research papers.',
    'Internet Archive': 'Find digitized books, recordings, and historical source material for analysis.',
    'Project Gutenberg': 'Download public-domain books as text for reading or permitted AI analysis.',
    'Google Books': 'Search books by title or passage and inspect previews or scanned editions.',
    'Perseus Digital Library': 'Read classical Greek and Latin works with translations and language tools.',
    'Sefaria': 'Read Jewish texts alongside linked translations and commentary.',
    'STEP Bible': 'Study Bible passages with links to original-language words and translations.',
    'Bible Odyssey': 'Read expert introductions to biblical people, places, and history.',
    'Wikidata Query Service': 'Ask structured questions of Wikidata and export results for a map or dataset.',
    'Google Dataset Search': 'Find datasets and then check who published them and when.',
    'Stanford HELM': 'Compare AI models using published benchmark methods and scores.',
    'Artificial Analysis': 'Compare AI models on measured speed, quality, price, and other metrics.',
    'LMArena': 'Compare answers from AI models through blind votes and published leaderboards.',
    'Awesome Memory for Agents': 'Find papers about ways AI agents store and use information from earlier work.',
    'Awesome Vision World Model': 'Find papers and demos about AI systems that learn how visual scenes change.',
}
research = [r for r in rows if r['category'] == 'Research']
assert set(r['name'] for r in research) == set(plain), 'Research set changed; review before editing'
for row in research:
    row['plain'] = plain[row['name']]
    row['description'] = plain[row['name']]
    assert row.get('firstStep') and row.get('use') and row.get('url')
html = html[:match.start(2)] + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + html[match.end(2):]
path.write_text(html)
print('Finalized', len(research), 'individual descriptions')

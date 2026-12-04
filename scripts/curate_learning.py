"""Curate the small Learning category from verified official pages."""
import html
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
index = root / 'classic.html'
source = index.read_text()
match = re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)', source, re.S)
rows = json.loads(match.group(2))
entries = {
    'YouLearn': {
        'description': 'An AI study app that turns your PDF, YouTube video, slides, or recorded lecture into notes, a question-and-answer chat, and practice quizzes.',
        'plain': 'Use it to study material you already have. You can ask about confusing parts and test your memory with a quiz.',
        'firstStep': 'Open YouLearn and choose Get Started. Add one short PDF or a YouTube lecture. Read its notes, ask the tutor one question about the material, then try a quiz and check the cited source.',
        'beginnerUse': 'Make a five-question study guide from a short lecture on a subject you want to learn.',
        'subcat': 'Study assistants',
        'preview': 'assets/learning-projects/youlearn.png',
        'linkStatus': 'working',
    },
    'Awesome LLM Apps': {
        'description': 'A free GitHub collection of example AI apps and agents. Each project has source code and setup instructions for learning how that kind of app works.',
        'plain': 'This is a collection of code examples, not a single app you can start using immediately. Many examples require programming and a model or API key.',
        'firstStep': 'Open the repository, scroll to the project list, and pick one simple example. Open that project folder and read its README for setup steps. Ask a coding assistant to explain unfamiliar commands before running them.',
        'beginnerUse': 'Study a document-chat example and plan your own question-answer app for a handful of files.',
        'subcat': 'Example projects',
        'preview': 'assets/learning-projects/awesome-llm-apps.png',
        'linkStatus': 'working',
    },
    'Prompt Engineering Tutorials': {
        'description': 'Hands-on lessons for testing different ways to ask an AI model for a useful answer. The lessons are Jupyter notebooks with explanations and runnable code.',
        'plain': 'A notebook combines written instructions and code you can run one section at a time. Some lessons may require Python and access to a model.',
        'firstStep': 'Open the GitHub repository and read the lesson list. Pick an introductory notebook, read its explanation, and compare the sample prompt and response. Follow its setup instructions before trying the code with your own example.',
        'beginnerUse': 'Compare two ways of asking an AI to explain an unfamiliar tool to a beginner.',
        'subcat': 'Courses & tutorials',
        'preview': 'assets/learning-projects/prompt-engineering.png',
        'linkStatus': 'working',
    },
}
for row in rows:
    if row.get('category') == 'Learning':
        row.update(entries[row['name']])
        row['accessNote'] = 'Official destination responded during this review. Check its current requirements before signing up or running code.'
source = source[:match.start(2)] + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + source[match.end(2):]
source = source.replace("'Learning':[['Courses & tutorials','Follow structured lessons.',r=>/course|tutorial|lesson|learn/.test((r.name+' '+r.description).toLowerCase())],['Books & reading','Read deeper guides and books.',r=>/book|reading|textbook/.test((r.name+' '+r.description).toLowerCase())],['Learning projects','Practice with examples.',r=>true]]", "'Learning':[['Study assistants','Turn source material into notes and practice.',r=>r.subcat==='Study assistants'],['Courses & tutorials','Follow lessons with examples.',r=>r.subcat==='Courses & tutorials'],['Example projects','Learn from working source code.',r=>r.subcat==='Example projects']]")
index.write_text(source)
deep = root / 'deep-library.json'
items = json.loads(deep.read_text())
items = [r for r in items if r.get('u') != 'https://toot.kytta.dev/?text=https://github.com/EbookFoundation/free-programming-books']
deep.write_text(json.dumps(items, ensure_ascii=False, separators=(',', ':')) + '\n')

folder = root / 'assets/learning-projects'
folder.mkdir(parents=True, exist_ok=True)
def card(title, subtitle, color, contents):
    shapes = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{fill}"/><text x="{tx}" y="{ty}" fill="{textcolor}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}">{html.escape(label)}</text>' for x,y,w,h,rad,fill,tx,ty,textcolor,size,weight,label in contents)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600" role="img" aria-label="Illustrated sample project for {html.escape(title)}"><rect width="960" height="600" fill="#101b2a"/><circle cx="804" cy="58" r="236" fill="{color}" opacity=".18"/><text x="58" y="80" fill="#9db1c9" font-family="Arial,sans-serif" font-size="22">SAMPLE PROJECT · ILLUSTRATION</text><text x="58" y="138" fill="white" font-family="Arial,sans-serif" font-size="42" font-weight="bold">{html.escape(title)}</text><text x="58" y="180" fill="#b8c9dc" font-family="Arial,sans-serif" font-size="23">{html.escape(subtitle)}</text><rect x="58" y="220" width="844" height="324" rx="22" fill="#1d3045" stroke="#38516b" stroke-width="2"/>{shapes}</svg>'''
specs = {
 'youlearn.svg': card('YouLearn', 'Turn a lecture into a study guide', '#53cab5', [(88,250,382,264,15,'#29465a',110,293,'#9de4d8',22,'bold','LECTURE NOTES'),(110,326,320,14,7,'#7294a9',110,338,'#7294a9',1,'normal',''),(110,361,269,14,7,'#7294a9',110,373,'#7294a9',1,'normal',''),(110,396,302,14,7,'#7294a9',110,408,'#7294a9',1,'normal',''),(497,250,370,264,15,'#235969',520,292,'#a5f4e5',22,'bold','PRACTICE QUIZ'),(520,344,308,65,12,'#377b85',540,384,'white',19,'normal','What was the key idea?'),(520,428,185,50,12,'#8be4cb',540,459,'#123846',18,'bold','Check answer')]),
 'awesome-llm-apps.svg': card('Awesome LLM Apps', 'Learn from an example document-chat app', '#9c84ed', [(88,254,262,250,15,'#35406a',110,296,'#ddd5ff',22,'bold','PROJECT FILES'),(110,347,200,42,9,'#565b93',127,374,'white',17,'normal','README  ·  setup'),(110,406,200,42,9,'#565b93',127,433,'white',17,'normal','app.py  ·  code'),(375,254,492,250,15,'#292f5c',398,296,'#ddd5ff',22,'bold','DOCUMENT CHAT'),(398,336,417,55,12,'#515a8d',419,369,'white',18,'normal','What does this guide explain?'),(432,418,380,65,12,'#6a569d',452,449,'white',18,'normal','Answer from your documents')]),
 'prompt-engineering.svg': card('Prompt Engineering Tutorials', 'Compare two prompts in a notebook lesson', '#e5a75f', [(88,252,780,78,15,'#5b463c',112,287,'#ffe4ba',21,'bold','PROMPT A'),(112,313,700,18,4,'#ae8365',112,327,'white',1,'normal',''),(88,351,780,78,15,'#654a39',112,385,'#ffe4ba',21,'bold','PROMPT B  ·  clearer instructions'),(112,413,630,13,4,'#ae8365',112,425,'white',1,'normal',''),(88,451,780,55,15,'#785d3d',112,486,'white',20,'bold','Compare responses and improve your request')]),
}
for name, svg in specs.items(): (folder/name).write_text(svg)
assert sum(r['category']=='Learning' for r in rows)==3
assert all((root/r['preview']).exists() for r in rows if r['category']=='Learning')
print('Curated three Learning entries; removed one unrelated share URL')

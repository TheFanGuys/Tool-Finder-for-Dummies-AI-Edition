"""Curate the first three repository-backed MCP resources."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parents[1]
data = root / 'deep-library.json'
out = root / 'assets/mcp-starter-projects'
out.mkdir(exist_ok=True)

review = {
 'github/github-mcp-server': (
  'GitHub MCP Server connects a compatible AI assistant to GitHub repositories, issues, pull requests and workflow results.',
  '1. Open GitHub’s README and choose its hosted server instructions for your AI app. 2. Connect your GitHub account with the permissions you need. 3. Ask the assistant to summarize one repository’s open issues, and open the cited issues on GitHub to check its answer.',
  'Summarize open issues in a sample website repository and identify which ones need attention first.',
  'Hosted connection needs a compatible MCP app and GitHub authorization. GitHub also documents a local server for apps without remote MCP support.',
  'github-issues.svg', ['Repository: sample website', 'Issues', '#18  Mobile menu overlaps cards', '#21  Broken category image', 'Assistant summary', 'Two open issues; inspect each on GitHub.']),
 'modelcontextprotocol/server-filesystem': (
  'Filesystem MCP Server gives an AI assistant access to only the computer folders you allow; it can read, search and, unless restricted, change files.',
  '1. Open its README and install it using the configuration for your MCP app. 2. Point it at a small test folder and start it in read-only mode. 3. Ask the assistant to list the folder and summarize one test document; check the original file.',
  'Find a note in a sample project folder and summarize it without changing the files.',
  'Requires a compatible local MCP app and Node.js. Choose allowed folders carefully; the server supports a read-only option.',
  'filesystem-notes.svg', ['Allowed folder: /sample-notes', 'Read only', 'meeting-notes.txt', 'project-plan.md', 'Search result', 'The plan mentions a Friday review.']),
 'modelcontextprotocol/server-git': (
  'Git MCP Server lets an AI assistant inspect a local Git project’s changes and history and, when allowed, perform Git actions.',
  '1. Read its README and install the Python-based server in a compatible MCP app. 2. Give it the literal path to a disposable local Git repository. 3. Ask for git status and the unstaged diff; compare the result with Git before trying write actions.',
  'Inspect a sample website’s changed files and summarize the diff before committing.',
  'Requires a local Git repository, Python setup and an MCP app. The server is in early development; some tools can commit or change branches.',
  'git-changes.svg', ['Project: sample-site', 'Working tree', 'M classic.html', 'M styles.css', 'Diff preview', '+ Improved mobile navigation']),
}

def svg(labels, filename):
 title, section, row1, row2, panel, result = map(escape, labels)
 shape = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500"><rect width="800" height="500" fill="#111b28"/><rect x="22" y="22" width="756" height="456" rx="20" fill="#1c3040"/><rect x="22" y="22" width="756" height="62" rx="20" fill="#2f4958"/><text x="46" y="62" fill="white" font-size="23" font-family="Arial" font-weight="bold">{title}</text><rect x="42" y="110" width="438" height="305" rx="14" fill="#284452"/><text x="62" y="146" fill="#c4f1dd" font-size="19" font-family="Arial" font-weight="bold">{section}</text><rect x="61" y="172" width="398" height="79" rx="10" fill="#395d68"/><text x="80" y="218" fill="white" font-size="18" font-family="Arial">{row1}</text><rect x="61" y="265" width="398" height="79" rx="10" fill="#395d68"/><text x="80" y="311" fill="white" font-size="18" font-family="Arial">{row2}</text><rect x="500" y="110" width="257" height="305" rx="14" fill="#325457"/><text x="520" y="147" fill="#d7f7bb" font-size="19" font-family="Arial" font-weight="bold">{panel}</text><foreignObject x="520" y="183" width="215" height="180"><div xmlns="http://www.w3.org/1999/xhtml" style="font:19px Arial;color:white;line-height:1.4">{result}</div></foreignObject><text x="43" y="455" fill="#abc0c3" font-size="14" font-family="Arial">Simulated project example · not a product screenshot</text></svg>'''
 import xml.etree.ElementTree as ET
 ET.fromstring(shape)
 (out / filename).write_text(shape)

rows = json.loads(data.read_text())
seen = set()
for row in rows:
 if row['c'] != 'MCP servers' or row['n'] not in review: continue
 d,h,e,p,img,labels = review[row['n']]
 row.update(d=d,h=h,e=e,p=p,i='assets/mcp-starter-projects/'+img)
 svg(labels,img)
 seen.add(row['n'])
assert seen == set(review), set(review)-seen
data.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
checked=root/'audit/mcp-official-checked.json'
statuses=json.loads(checked.read_text())
for row in rows:
 if row['n'] in review and row['c']=='MCP servers':
  statuses[row['u']]={'status':'reviewed','checked_at':'2026-12-01','method':'Official repository and README reviewed'}
checked.write_text(json.dumps(statuses,indent=2)+'\n')
print('Reviewed',len(seen),'MCP resources')

page=root/'classic.html'
html=page.read_text()
html=html.replace("deep-library.json?v=map-projects-119", "deep-library.json?v=mcp-starters-3")
html=html.replace("mcp-official-checked.json?v=official-batch-3", "mcp-official-checked.json?v=official-batch-4")
html=html.replace("a.href=r.url;a.rel='noopener noreferrer';const copy=", "a.href=r.url;a.target='_blank';a.rel='noopener noreferrer';a.title='Open '+new URL(r.url).hostname+' in a new tab';const copy=")
html=html.replace("example.href=r.exampleSite.url;example.rel='noopener noreferrer';foot.append(example)", "example.href=r.exampleSite.url;example.target='_blank';example.rel='noopener noreferrer';foot.append(example)")
page.write_text(html)

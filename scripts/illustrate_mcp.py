"""Give the large MCP collection useful, clearly simulated example cards."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
data = ROOT / 'deep-library.json'
rows = json.loads(data.read_text())
changed = 0
for row in rows:
    if row['c'] != 'MCP servers':
        continue
    name = row['n'].strip()
    topic = row.get('s', '').strip()
    if topic.lower() in {'aggregators', 'community servers', 'official servers', 'miscellaneous', 'other'}:
        topic = 'the task described on its page'
    else:
        topic = topic.lower()
    row['h'] = (
        f'1. Open {name} and find its installation or connection guide. '
        '2. Add the server to an AI assistant that supports MCP, using the '
        'exact command and credentials from that guide. '
        f'3. Ask the assistant to list what {name} can access, then try one '
        f'read-only question about {topic}. Grant write access only if you need it.'
    )
    changed += 1
data.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n')

page = ROOT / 'classic.html'
html = page.read_text()
start = html.index('function entryIllustration(r){')
end = html.index('\nfunction preview(r)', start)
html = html[:start] + '''function entryIllustration(r){
  const esc=x=>String(x||'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}[c]));
  const cut=(x,n)=>Array.from(String(x||'')).slice(0,n).join('');
  const name=esc(cut(r.name||'AI tool',34));
  const topic=esc(cut(r.subcat||r.category||'AI workflow',38));
  const desc=esc(cut((r.description||'Try a small task').replace(/\\s+/g,' '),68));
  let hash=0;for(const c of r.url||r.name)hash=(hash*33+c.charCodeAt(0))>>>0;
  const colors=['#bff18b','#86d5ef','#eab497','#c5a4f4','#8fe0b6'];
  const accent=colors[hash%colors.length];
  const mcp=r.category==='MCP servers';
  const left=mcp?'AI assistant':'Your project';
  const right=mcp?'Example response':'Example result';
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="400" viewBox="0 0 640 400" role="img" aria-label="Simulated example workflow for ${name}">
    <rect width="640" height="400" fill="#101b28"/>
    <rect x="18" y="18" width="604" height="364" rx="20" fill="#1d3040" stroke="#56727a"/>
    <rect x="18" y="18" width="604" height="43" rx="20" fill="#314a56"/>
    <circle cx="45" cy="39" r="6" fill="#e38f8f"/><circle cx="65" cy="39" r="6" fill="#edc078"/><circle cx="85" cy="39" r="6" fill="#91d2a4"/>
    <text x="112" y="45" fill="#e6f0e8" font-family="Arial" font-size="16" font-weight="bold">${name}</text>
    <text x="38" y="96" fill="${accent}" font-family="Arial" font-size="12" font-weight="bold">ILLUSTRATIVE EXAMPLE · ${topic}</text>
    <rect x="38" y="116" width="256" height="190" rx="16" fill="#283e4e" stroke="#58727d"/>
    <circle cx="67" cy="148" r="13" fill="${accent}"/><text x="89" y="154" fill="#e6f0e8" font-family="Arial" font-size="17" font-weight="bold">${left}</text>
    <rect x="58" y="178" width="218" height="102" rx="12" fill="#172c39"/>
    <text x="72" y="204" fill="#a9cbd0" font-family="Arial" font-size="14">Connect to</text>
    <text x="72" y="229" fill="${accent}" font-family="Arial" font-size="17" font-weight="bold">${esc(cut(r.name||'AI tool',24))}</text>
    <text x="72" y="258" fill="#c9d9d8" font-family="Arial" font-size="13">Try a small task →</text>
    <path d="M307 210h34m-10-10 10 10-10 10" stroke="${accent}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    <rect x="352" y="116" width="250" height="190" rx="16" fill="#253b49" stroke="${accent}"/>
    <circle cx="381" cy="148" r="13" fill="${accent}"/><text x="404" y="154" fill="#e6f0e8" font-family="Arial" font-size="17" font-weight="bold">${right}</text>
    <rect x="373" y="181" width="207" height="14" rx="7" fill="${accent}" opacity=".8"/>
    <rect x="373" y="212" width="176" height="10" rx="5" fill="#80a4aa"/>
    <rect x="373" y="232" width="195" height="10" rx="5" fill="#80a4aa"/>
    <rect x="373" y="262" width="91" height="23" rx="11" fill="#3e6370"/>
    <text x="38" y="340" fill="#dcebe9" font-family="Arial" font-size="14">${desc}</text>
    <text x="38" y="365" fill="#91abb0" font-family="Arial" font-size="12">Example illustration, not a screenshot of the linked site</text>
  </svg>`;
  return 'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);
}''' + html[end:]
# Previous generated previews for imported records are generic card blocks.
# Keep the 119 individually curated Maps images and any explicit record image.
html = html.replace('preview:r.i||images[r.u]||entryIllustration({name:r.n,url:r.u,description:r.d,category:r.c})',
                    "preview:r.i||(r.c==='Maps & GeoJSON'?images[r.u]:null)||entryIllustration({name:r.n,url:r.u,description:r.d,category:r.c,subcat:r.s})")
if 'function importExample(r)' not in html:
    html = html.replace('function renderSourceCategories(){', '''function importExample(r){
  const name=r.n,topic=(r.s||'one small task').toLowerCase();
  if(r.c==='MCP servers')return 'A test AI assistant uses '+name+' to answer one read-only question about '+topic+'.';
  if(r.c==='Agent skills'||r.c==='Claude Code (agents, commands, hooks)'||r.c==='Prompts & instructions')return 'Use '+name+' to help an AI assistant work through a small '+topic+' task.';
  if(r.c==='Maps & GeoJSON')return 'Make a small map using '+name+' and check the underlying data source.';
  return 'Try a small '+topic+' example with '+name+' and inspect the result.';
}
function renderSourceCategories(){''')
html = html.replace('use:r.h||importStep(r),firstStep:r.h||importStep(r)',
                    'use:importExample(r),firstStep:r.h||importStep(r)')
html = html.replace('beginnerUse:r.h||importStep(r)', 'beginnerUse:importExample(r)')
page.write_text(html)
print(f'Added named MCP steps to {changed:,} entries and illustrative workflow previews.')

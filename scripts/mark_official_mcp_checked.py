"""Show the reviewed status for official MCP provider pages."""
from pathlib import Path
p=Path('classic.html')
s=p.read_text()
replacements={
 "fetch('./audit/maps-live.json').then(x=>x.ok?x.json():{}).catch(()=>({}))]).then(([rows,images,audit,originalAudit,brokenLinks,mapsAudit])": "fetch('./audit/maps-live.json').then(x=>x.ok?x.json():{}).catch(()=>({})),fetch('./audit/mcp-official-checked.json').then(x=>x.ok?x.json():{}).catch(()=>({}))]).then(([rows,images,audit,originalAudit,brokenLinks,mapsAudit,officialChecked])",
 "mapsAudit[r.u]?.status==='responded'||audit[r.u]?.status==='working'?'Link responded during the latest check.'": "officialChecked[r.u]?.status==='reviewed'?'Official provider page reviewed on December 1, 2026.':'Link has not been confirmed working.'",
 "Link has not been confirmed working. Some websites block automatic checks.": "Link has not been confirmed working. Some websites block automatic checks.",
 "linkStatus:mapsAudit[r.u]?.status==='responded'?'working':audit[r.u]?.status||'unverified'": "linkStatus:officialChecked[r.u]?.status==='reviewed'?'reviewed':mapsAudit[r.u]?.status==='responded'?'working':audit[r.u]?.status||'unverified'",
 "r.linkStatus==='working'?'✓ Link responded to check':'○ Link not verified'": "r.linkStatus==='working'?'✓ Link responded to check':r.linkStatus==='reviewed'?'✓ Official page reviewed':'○ Link not verified'",
}
# The access note is replaced as a whole to retain the existing map and audit checks.
replacements.pop("mapsAudit[r.u]?.status==='responded'||audit[r.u]?.status==='working'?'Link responded during the latest check.'")
replacements.pop("Link has not been confirmed working. Some websites block automatic checks.")
old="(mapsAudit[r.u]?.status==='responded'||audit[r.u]?.status==='working'?'Link responded during the latest check.':'Link has not been confirmed working. Some websites block automatic checks.')"
new="(officialChecked[r.u]?.status==='reviewed'?'Official provider page reviewed on December 1, 2026.':mapsAudit[r.u]?.status==='responded'||audit[r.u]?.status==='working'?'Link responded during the latest check.':'Link has not been confirmed working. Some websites block automatic checks.')"
replacements[old]=new
for old,new in replacements.items():
    assert s.count(old)==1,(old,s.count(old))
    s=s.replace(old,new)
p.write_text(s)
print('Official MCP review status wired into cards.')

# Publish this focused status correction.

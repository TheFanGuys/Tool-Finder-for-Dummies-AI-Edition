"""Replace the generic ElevenLabs card and remove duplicate historical imports."""
from pathlib import Path
import json,re

root=Path(__file__).resolve().parents[1]
page=root/'classic.html'
s=page.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',s,re.S)
assert m
featured=json.loads(m.group(2))
matches=[r for r in featured if r['name']=='ElevenLabs']
assert len(matches)==1
card=matches[0]
card.update({
 'url':'https://elevenlabs.io/text-to-speech',
 'description':'Turn written words into a spoken recording using an AI voice. You can listen, adjust the wording or voice, and download the audio for a project.',
 'use':'A 30-second narrated story about the Arizona night sky, ready to add to a short video or audio guide.',
 'beginnerUse':'Make a 30-second narrated story about the Arizona night sky and listen to the finished audio.',
 'firstStep':'1. Open Text to Speech and create an ElevenLabs account if asked. 2. Paste two or three sentences about the night sky. 3. Preview a voice, choose it, and select Generate. 4. Listen for mispronounced words, edit the text, then download the audio you like.',
 'plain':'This is a website for generating audio. The pictured story is a simulated sample project, not a screenshot or recording made by ElevenLabs.',
 'accessNote':'The official text-to-speech page and current quickstart were reviewed. An account is needed to save or download work; check current credits, plan terms, and rights before publishing.',
 'preview':'assets/voice-projects/elevenlabs-night-sky.webp',
 'previewKind':'audio',
 'subcat':'AI narration',
 'linkStatus':'working',
})
new=json.dumps(featured,ensure_ascii=False,separators=(',',':'))
s=s[:m.start(2)]+new+s[m.end(2):]
page.write_text(s)

data=root/'deep-library.json'
rows=json.loads(data.read_text())
remove={'Eleven Labs','Eleven Labs Beta'}
assert {r['n'] for r in rows if r['n'] in remove and r['c']=='AI tools & LLM apps'}==remove
rows=[r for r in rows if not (r['c']=='AI tools & LLM apps' and r['n'] in remove)]
assert len({r['u'].rstrip('/').lower() for r in rows})==len(rows)
data.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')

plan=root/'CONTINUATION-PLAN.md'
p=plan.read_text()
note='\n- December 1, 2026: Replaced the generic ElevenLabs AI voice card with a distinct illustrated Arizona night-sky narration project. Corrected the core product URL and beginner instructions. Removed the imported Eleven Labs duplicate and obsolete Eleven Labs Beta article; the separate hosted ElevenLabs MCP connector remains in MCP servers. See `audit/elevenlabs-image-fix.md`.\n'
if note not in p:plan.write_text(p+note)
print('Updated featured ElevenLabs and removed two imported duplicates.')

"""Review Design cards, give a concrete first action, and reserve real page previews."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'classic.html';html=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S);rows=json.loads(m.group(2))
items=[r for r in rows if r['category']=='Design'];assert len(items)==48
steps={
'Tripo AI':'Enter a short object description, generate a model, and inspect all sides before downloading.',
'Canva':'Start a square graphic, choose a template, replace the text and picture, then export a sample.',
'Midjourney':'Enter one specific visual prompt, compare the variations, and refine the closest result.',
'Ideogram':'Enter a short image prompt with the exact words you want visible; inspect spelling before export.',
'Leonardo AI':'Create one image with a simple prompt, then compare variations and download the best fit.',
'Figma':'Open a mobile screen design and try an AI-assisted layout suggestion before editing by hand.',
'Photoroom':'Upload a sample product photo, remove its background, and inspect the cutout edges.',
'remove.bg':'Upload a sample image, preview the cutout, and download it only if the edges look clean.',
'FLUX by Black Forest Labs':'Open its image tools, check the available model and terms, then try one visual prompt.',
'Napkin AI':'Paste a short paragraph, choose a generated visual, and correct every label before sharing.',
'UI UX Pro Max':'Read the README and install instructions, then try one design review in a supported coding agent.',
'Taste Skill':'Read the README, install it in a supported agent, and ask for one specific design critique.',
'shadcn/ui':'Browse one dialog or form component; use its pattern in an AI-built React project if applicable.',
'Tailwind CSS':'Open the documentation and try a small style change in a generated web project.',
'Radix UI primitives':'Open one accessible component example and compare its behavior with your app.',
'ComfyUI':'Read the setup guide, load a starter workflow, and check model and computer requirements.',
'Upscayl':'Install the desktop app, upscale a low-resolution image, and compare it at full size.',
'Civitai':'Search for an image model, read its license and sample outputs, then test with permitted images.',
'Krea':'Open image generation, try one prompt, and compare the result with its enhancement tools.',
'Adobe Express':'Start a social graphic and try its AI image or text feature before exporting.',
'Microsoft Designer':'Describe a simple graphic, edit the generated layout, and review the final text.',
'Photopea':'Open a layered image, adjust one layer, and export a copy for an AI-assisted project.',
'GIMP':'Open a photo, make one correction, and export a copy for the visual project.',
'Inkscape':'Draw one scalable icon, add labels, and export SVG for a site built with AI assistance.',
'Krita':'Open an illustration, refine one area, and export a version for an AI art workflow.',
'Blender':'Open a sample 3D scene and test a model or asset produced by an AI generator.',
'Figma Community':'Search for a mobile UI kit, inspect its license, and duplicate a suitable file.',
'Google Fonts':'Choose a readable font pair, inspect its license, and test it on your AI-built site.',
'Unsplash':'Search a visual theme, check the photo license, and download a candidate background.',
'Pexels':'Search a topic, check usage terms, and preview a photo in your AI-assisted mockup.',
'Openverse':'Search images, filter the license, and verify the license on the original item page.',
'The Met Open Access':'Search an artifact, open its object record, and check its open-access status.',
'Meshy':'Describe a 3D object, generate it, and inspect its geometry before using it in a scene.',
'Hunyuan3D':'Read hardware and license requirements, then follow the official image-to-3D example.',
'TRELLIS':'Inspect the README demo, check GPU requirements, and try a sample image-to-3D run.',
'Stable Fast 3D':'Check the model license and requirements, then run the official sample image.',
'Spline':'Open a starter scene, import or build one 3D object, and test it on a phone-sized canvas.',
'Vectary':'Open a template, add one 3D object, and share a view-only concept.',
'Sketchfab':'Search a 3D model, read the item license, and preview it in the browser.',
'Poly Haven':'Choose a CC0 material or environment map and test it on an AI-generated 3D asset.',
'Smithsonian Open Access':'Search a collection item, open its record, and check reuse metadata.',
'Wikimedia Commons':'Open a file page and check its source, author, and license before reuse.',
'OpenMoji':'Find one icon, inspect its license and attribution requirement, and download SVG.',
'Phosphor Icons':'Search for a control icon, compare weights, and export SVG for an AI-built interface.',
'Kubai Icons':'Browse the README, check its license, and try one icon in an interface mockup.',
'InvokeAI':'Read the install guide and hardware requirements, then make a sample image in its workspace.',
'Open Generative AI':'Read the README, check hosting and model requirements, and run one sample generation.',
}
assert len(steps)==47
for r in items:
 if r['name']=='Krea' and r['url'].rstrip('/').endswith('/video'):
  r['category']='Video & audio';continue
 assert r['name'] in steps,r['name']
 r['firstStep']=steps[r['name']]
 r['beginnerUse']=r['use']
 r['preview']='assets/design-pages/'+re.sub('[^a-z0-9]+','-',r['name'].lower()).strip('-')+'.webp'
 r['plain']='Check the original page for current features, terms, and limits.'
design=[r for r in rows if r['category']=='Design'];assert len(design)==47
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):]
html=html.replace("(r.category==='Research'?r.plain:r.description+' '+(r.plain||'Explore this resource and see whether it helps your project.'))","(r.category==='Research'||r.category==='Design'?r.description:r.description+' '+(r.plain||'Explore this resource and see whether it helps your project.'))")
p.write_text(html)
(root/'audit/design-category.md').write_text('# Design category\n\nOriginal: 48. One Krea video destination moved to Video & audio; 47 distinct Design sources retained. Each has an actionable first step and a specific example. Captures are recorded separately.\n')

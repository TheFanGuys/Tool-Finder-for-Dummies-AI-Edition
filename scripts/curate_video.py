"""Curate Video & audio cards for direct source pages and concrete starter tasks."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'classic.html';h=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',h,re.S);rows=json.loads(m.group(2))
items=[r for r in rows if r['category']=='Video & audio'];assert len(items)==67
steps={
'Kling AI':'Start a short text-to-video prompt, choose a duration, and inspect movement before export.',
'CapCut':'Import a short clip, generate captions, correct the words, then export a sample.',
'ElevenLabs':'Paste a short paragraph, listen to two voices, adjust the wording, and download one recording.',
'Podcastle':'Record a short voice sample, try noise cleanup, and listen before exporting.',
'HeyGen':'Choose an avatar, enter a short script, and preview pronunciation before rendering.',
'Synthesia':'Choose a presenter and slide template, enter a few lines, and preview the sample lesson.',
'Runway':'Start with a still or prompt, render a brief motion test, and compare revisions.',
'Pika':'Upload one still image, animate it with a short prompt, and inspect the output.',
'Luma AI':'Try a brief video prompt and compare motion consistency across two results.',
'Suno':'Describe a music style and topic, generate a draft, and listen before any public use.',
'Udio':'Enter a short music prompt, compare two generations, and check reuse terms.',
'Adobe Firefly':'Open the video tool, generate a short clip, and check the plan and content terms.',
'Hailuo AI':'Start a short scene prompt, select a style, and inspect the finished motion.',
'PixVerse':'Try one image-to-video effect on a sample image and inspect the transition.',
'Vidu':'Upload one still or enter a scene prompt, render a short clip, and review artifacts.',
'YouArt':'Choose image or video generation, try one small prompt, and compare output.',
'Fable':'Inspect its creation tools, try a small scene if accessible, and confirm current availability.',
'InVideo AI':'Write a brief script, let the tool draft scenes, then check visuals and narration.',
'OpusClip':'Upload a short permitted video, review suggested clips, and correct captions.',
'Captions':'Import a clip, generate subtitles, correct names, and export a short version.',
'Descript':'Import a recording, edit one sentence in the transcript, and listen to the cut.',
'Veo by Google':'Read the official model page, find a supported creation product, and try a short prompt there.',
'Seedance by ByteDance':'Read the model page and current access route before trying one short scene.',
'Sora by OpenAI':'Open the current product page, check availability, and test one short scene prompt.',
'Google Flow':'Create a small scene with a prompt, inspect the shot, and adjust before export.',
'Krea':'Open its video workspace, animate a still, and compare enhancement options.',
'Clipchamp':'Import a short video, add captions and a title, then export a preview.',
'Wan 2.2 source':'Read the README, confirm model and GPU requirements, then run its sample command.',
'DaVinci Resolve':'Import a short AI-generated clip, correct color, and export a test file.',
'Kdenlive':'Import a sample clip, trim it, add a title, and export a short draft.',
'Shotcut':'Open a sample video, cut a segment, and export with an appropriate preset.',
'OBS Studio':'Record a short screen demo of an AI tool and review audio levels.',
'FFmpeg':'Read one official command example, convert a test clip, and verify the output.',
'HandBrake':'Open a sample AI-generated video, select a smaller preset, and compare quality.',
'Whisper':'Read the README, transcribe a permitted short audio sample, and correct errors.',
'Whisper.cpp':'Read local build instructions, run a short transcription, and compare timing.',
'Audacity':'Record or import a voice sample, remove noise carefully, and export WAV.',
'Auphonic':'Upload a non-sensitive voice sample, process it, and compare loudness.',
'Riverside':'Record a short remote sample, inspect the separate tracks, and export a clip.',
'LTX Video':'Read hardware and model terms, then run the repository’s official sample.',
'HunyuanVideo':'Inspect the official README, check model access and hardware, and try its demo.',
'CogVideoX':'Read the model setup guide, use the sample prompt, and compare a short output.',
'LivePortrait':'Read the README, use a permitted portrait and driving clip, and review the animation.',
'XTTS by Coqui':'Read the voice and licensing rules, then run the official speech example.',
'Piper TTS':'Download a supported voice model, synthesize a sentence locally, and listen.',
'MusicGen':'Read AudioCraft setup, generate a short sample, and check the model terms.',
'Freesound':'Search for an effect, open its file page, and check the specific license.',
'Descript Underlord':'Open its feature guide, import a sample clip, and try one suggested edit.',
'VEED':'Import a short clip, auto-caption it, correct mistakes, and export a preview.',
'Kapwing':'Upload a sample video, add subtitles, and export a short draft.',
'VEED AI Avatars':'Choose an avatar, type two sentences, and preview the spoken result.',
'Turboscribe':'Upload a small audio file, transcribe it, and correct names in the result.',
'MacWhisper':'Check the current app download and Mac requirements, then transcribe a short file.',
'OpenAI TTS docs':'Read the official request example and generate a short test line with your own API setup.',
'OpenAI speech-to-text docs':'Follow the official audio input example and inspect a test transcript.',
'ElevenLabs Dubbing':'Upload a permitted clip, select a target language, and review translation and voice.',
'Rea-Video':'Read the README, try a permitted reference clip, and review its shot breakdown.',
'Awesome Opus 5.5 Videos':'Open a sample film entry, inspect its prompt or code, and follow the original author.',
'Lemo-Opuscar':'Read the style list and usage guide, try one style on a small clip.',
'EffectCraft':'Inspect the project demo and build instructions, then try one effect in a test project.',
'Remotion':'Read the starter guide, render a short React composition, and view its output.',
'HyperFrames':'Read the setup guide, import an HTML scene, and render a sample MP4.',
'OpenMontage':'Read its README, run a small sample with a coding agent, and inspect the assembled video.',
'VoiceCraft':'Check model requirements and consent, then run the official audio-edit example.',
'Coqui AI TTS':'Check setup and model terms, then synthesize a short sentence from the official example.',
}
assert len(steps)==65
for r in items:
 if r['name']=='Grok':r['category']='AI tools & LLM apps';continue
 if r['name']=='Wispr Flow':r['category']='Productivity';continue
 assert r['name'] in steps,r['name']
 r['firstStep']=steps[r['name']];r['beginnerUse']=r['use']
 r['preview']='assets/video-pages/'+re.sub('[^a-z0-9]+','-',r['name'].lower()).strip('-')+'.webp'
video=[r for r in rows if r['category']=='Video & audio'];assert len(video)==65
h=h[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+h[m.end(2):]
h=h.replace("r.category==='Research'||r.category==='Design'?r.description","r.category==='Research'||r.category==='Design'||r.category==='Video & audio'?r.description")
p.write_text(h)
(root/'audit/video-category.md').write_text('# Video & audio category\n\nOriginal: 67 cards. Grok moved to general AI apps and Wispr Flow moved to Productivity. The 65 retained tools cover creation, recording, editing, transcription, models, and permitted sound assets. Each has a specific beginner action and use case; source screenshots are audited separately.\n')

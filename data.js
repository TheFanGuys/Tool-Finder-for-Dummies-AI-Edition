/* Tool Finder v2 — shared content. Edit text here; pages read it. */
window.TF = {
  goals: [
    { id: 'video', title: 'Make a video', sub: 'Clips, reels, explainers', time: 'About 20 minutes the first time',
      intro: 'From phone clips to a finished 30-second video with captions and music.',
      before: 'Loose phone clips', after: 'Finished video with captions',
      step: 'Start with a free editor. Drop in your clips, let AI add captions, export for your phone.',
      tools: [
        { n: 'DaVinci Resolve', url: 'https://www.blackmagicdesign.com/products/davinciresolve', f: 'Free', d: 'A full editor used for real films. The free version covers almost everything.', best: 'a computer and more control' },
        { n: 'CapCut', url: 'https://www.capcut.com/', f: 'Free plan', d: 'Edit on your phone. Auto captions, music and templates in a few taps.', best: 'quick phone edits' },
        { n: 'Kdenlive', url: 'https://kdenlive.org/', f: 'Free, open source', d: 'A simple editor for Windows, Mac and Linux. No account needed.', best: 'an older computer' } ],
      steps: ['Pick 3 to 5 short clips from your phone.', 'Open CapCut, start a new project, and add the clips.', 'Tap Captions, then Auto captions. Fix any wrong words.', 'Add music, export at 1080p, and post it.'],
      lesson: 7, demo: 'listen' },
    { id: 'design', title: 'Design a picture', sub: 'Logos, flyers, posts', time: 'About 15 minutes',
      intro: 'A flyer, social post or simple logo that looks like a pro made it.',
      before: 'Blank page and an idea', after: 'Finished flyer',
      step: 'Pick a template, swap in your words, and let AI suggest a few looks.',
      tools: [
        { n: 'Canva', url: 'https://www.canva.com/', f: 'Free plan', d: 'Thousands of templates for posts, flyers and cards, plus AI image tools.', best: 'fast, good-looking results' },
        { n: 'Photopea', url: 'https://www.photopea.com/', f: 'Free', d: 'A Photoshop-style editor that runs in your browser. Nothing to install.', best: 'editing a photo you have' },
        { n: 'Krita', url: 'https://krita.org/', f: 'Free, open source', d: 'A painting and drawing app for your computer.', best: 'drawing from scratch' } ],
      steps: ['Write the words that must be on it: name, date, phone number.', 'In Canva, search a template like "business flyer".', 'Swap in your words and your logo or photo.', 'Download as PNG for posting or PDF for printing.'],
      lesson: 6, demo: 'tag' },
    { id: 'app', title: 'Build an app', sub: 'Websites and tools', time: 'About 30 minutes for a first version',
      intro: 'Describe what you want in plain words and get a working web app back.',
      before: 'Idea on a napkin', after: 'Working app on a phone',
      step: 'Describe the app in plain words, then fix it one small change at a time.',
      tools: [
        { n: 'Bolt.new', url: 'https://bolt.new/', f: 'Free plan', d: 'Type an idea and get a working site you can click through.', best: 'a first version fast' },
        { n: 'Replit', url: 'https://replit.com/', f: 'Free plan', d: 'Build, run and share an app in one place.', best: 'keeping it online' },
        { n: 'Aider', url: 'https://aider.chat/', f: 'Free, open source', d: 'An AI pair-coder that edits the files on your computer.', best: 'people already using code' } ],
      steps: ['Write 3 sentences: who it is for, what it does, what the main screen shows.', 'Paste them into Bolt.new and let it build.', 'Click through it. Ask for one fix at a time.', 'Use the Deploy button to get a link you can open on your phone.'],
      lesson: 17, demo: 'chat' },
    { id: 'voice', title: 'Voice and music', sub: 'Narration, songs, sound', time: 'About 10 minutes',
      intro: 'A natural-sounding voiceover for a video, or a short song from one sentence.',
      before: 'A short script', after: 'Sound wave becoming a song',
      step: 'Write a short script or song idea, make two versions, keep the best.',
      tools: [
        { n: 'ElevenLabs', url: 'https://elevenlabs.io/text-to-speech', f: 'Free plan', d: 'Natural voices that read your script out loud.', best: 'narration' },
        { n: 'Suno', url: 'https://suno.com/', f: 'Free plan', d: 'Writes and sings a whole song from a sentence.', best: 'jingles and fun songs' },
        { n: 'Descript', url: 'https://www.descript.com/', f: 'Free plan', d: 'Edit audio and video by editing the words on screen.', best: 'cleaning up recordings' } ],
      steps: ['Write the script, about 75 words for 30 seconds.', 'Paste it into ElevenLabs and pick a voice.', 'Play it back. Change one word or the voice if it sounds off.', 'Download the MP3 and drop it into your video.'],
      lesson: 8, demo: 'listen' },
    { id: 'phone', title: 'AI on my phone', sub: 'Private, works offline', time: 'About 10 minutes plus download',
      intro: 'A chat assistant that runs on your phone, even in Airplane Mode.',
      before: 'Phone with no signal', after: 'Phone chatting offline',
      step: 'Install a free app, download a small model on Wi-Fi, then try it in Airplane Mode.',
      tools: [
        { n: 'PocketPal AI', url: 'https://pocketpal.dev/', f: 'Free', d: 'Chat with a small model that lives on your phone.', best: 'iPhone and Android' },
        { n: 'Google AI Edge Gallery', url: 'https://github.com/google-ai-edge/gallery', f: 'Free', d: 'Try Google’s on-device models.', best: 'Android tinkerers' },
        { n: 'Try it here', url: 'index.html#try', f: 'Free, in this page', d: 'This site can run a small model right in your browser.', best: 'a 1-minute test' } ],
      steps: ['On Wi-Fi, install PocketPal AI.', 'Open Models and download one of the small suggested models.', 'Tap Load and ask a simple question.', 'Turn on Airplane Mode and ask another to confirm it works offline.'],
      lesson: 4, demo: 'chat' },
    { id: 'computer', title: 'AI on my computer', sub: 'No account needed', time: 'About 15 minutes plus download',
      intro: 'A ChatGPT-style assistant that runs on your own computer, privately.',
      before: 'Laptop with Wi-Fi off', after: 'Laptop running a chatbot',
      step: 'Install one app, download a small model, and chat with Wi-Fi off.',
      tools: [
        { n: 'LM Studio', url: 'https://lmstudio.ai/', f: 'Free', d: 'The easiest way to download and chat with models.', best: 'first-timers' },
        { n: 'Ollama', url: 'https://ollama.com/', f: 'Free, open source', d: 'Simple and fast, and many other apps plug into it.', best: 'connecting to other tools' },
        { n: 'Jan', url: 'https://www.jan.ai/', f: 'Free, open source', d: 'A ChatGPT-style app that runs offline.', best: 'a familiar chat screen' } ],
      steps: ['Install LM Studio from its website.', 'In Discover, download a small model that fits your computer’s memory.', 'Load it and ask one question.', 'Turn off Wi-Fi and ask another.'],
      lesson: 2, demo: 'chat' },
    { id: 'team', title: 'Build an AI team', sub: 'Agents that work together', time: 'An afternoon to learn',
      intro: 'Several AI helpers, each with one job, passing work down the line. Some call it an agent army or an AI office.',
      before: 'One person doing every job', after: 'A team of AI helpers passing work along',
      step: 'Give each helper one job, like researcher, writer and checker, and let them pass the work down the line.',
      tools: [
        { n: 'n8n', url: 'https://n8n.io/', f: 'Free to self-host', d: 'Drag-and-drop workflows with AI agent steps. The online version is paid.', best: 'no-code builders' },
        { n: 'CrewAI', url: 'https://www.crewai.com/', f: 'Free, open source', d: 'Teams of agents with set roles, goals and tasks. Needs some Python.', best: 'a quick team prototype' },
        { n: 'LangGraph', url: 'https://www.langchain.com/langgraph', f: 'Free, open source', d: 'Full control over how agents hand off work. Needs Python.', best: 'bigger builds' } ],
      steps: ['Write the job as a crew: who researches, who writes, who checks.', 'In n8n, start from an AI agent template.', 'Give each agent one clear instruction and one tool.', 'Run it on a small test task and read every step it took.'],
      lesson: 16, demo: null }
  ],

  lessons: [
    { g: 'The basics', t: 'Assistants', min: '2 min', plain: 'An AI assistant is a chat app you talk to in plain words. It can write, explain, plan and look things up.', like: 'A smart helper on the phone who has read a huge library, but can still be wrong.', words: 'Chatbot, assistant, model', try: 'Ask an assistant to explain your job to a 10-year-old. Then ask it to make it shorter.',
      tools: [['Claude', 'https://claude.ai/', 'Free plan, strong at writing and code'], ['ChatGPT', 'https://chatgpt.com/', 'Free plan, all-round helper'], ['Gemini', 'https://gemini.google.com/', 'Free, works with Google apps']] },
    { g: 'The basics', t: 'Prompts', min: '3 min', plain: 'A prompt is what you type to an assistant. Clear prompts get better answers on the first try.', like: 'Giving a new helper a work order: who they are, the job, details, and how you want it handed back.', words: 'Prompt, context, output format', builder: true,
      tools: [['Claude', 'https://claude.ai/', 'Try your prompt here'], ['ChatGPT', 'https://chatgpt.com/', 'Compare the answer here'], ['Gemini', 'https://gemini.google.com/', 'A third opinion']] },
    { g: 'The basics', t: 'Models', min: '2 min', plain: 'The model is the brain behind an assistant. Big ones live online; small ones can run on your phone or computer.', like: 'The engine inside the truck. Same cab, different engines.', words: 'Model, parameters, local vs cloud', try: 'Try the live chat on the home page. It is a tiny model running on your device. Notice what it gets wrong.',
      tools: [['LM Studio', 'https://lmstudio.ai/', 'Run a model on your computer'], ['Ollama', 'https://ollama.com/', 'Free, simple local models'], ['Hugging Face', 'https://huggingface.co/', 'Free library of models']] },
    { g: 'The basics', t: 'Context and memory', min: '3 min', plain: 'An assistant can only keep so much in mind at once. Long chats get fuzzy, so start fresh and give it the key facts again.', like: 'A clipboard that only holds so many pages. Add more and the first ones fall off.', words: 'Context window, tokens, memory', try: 'Start a new chat and paste a short "about me" note at the top before your question. Compare the answer.',
      tools: [['Claude Projects', 'https://claude.ai/', 'Keep files and notes with a chat'], ['ChatGPT memory', 'https://chatgpt.com/', 'Remembers facts you allow'], ['NotebookLM', 'https://notebooklm.google.com/', 'Free, answers from your files']] },
    { g: 'The basics', t: 'AI on your phone', min: '2 min', plain: 'Some AI runs right on your phone with no internet. It is smaller and slower, but private.', like: 'A pocket meter instead of the big one in the shop.', words: 'On-device, offline, small model', try: 'Install PocketPal AI, download a small model on Wi-Fi, then chat in Airplane Mode.',
      tools: [['PocketPal AI', 'https://pocketpal.dev/', 'Free, chat offline'], ['Google AI Edge Gallery', 'https://github.com/google-ai-edge/gallery', 'Free, try on-device models'], ['Claude app', 'https://claude.ai/download', 'Voice chat on the go']] },
    { g: 'The basics', t: 'Staying safe', min: '2 min', plain: 'AI can be confidently wrong. Check facts, keep private info out, and know where your data goes.', like: 'Trust, but verify the meter reading.', words: 'Hallucination, privacy, local AI', try: 'Ask an assistant a question you already know the answer to. Then ask: "Where did that come from?"',
      tools: [['Perplexity', 'https://www.perplexity.ai/', 'Answers with sources'], ['LM Studio', 'https://lmstudio.ai/', 'Keeps data on your computer'], ['NotebookLM', 'https://notebooklm.google.com/', 'Answers only from your files']] },
    { g: 'Make things', t: 'Making images', min: '3 min', plain: 'Describe a picture in words and AI draws it. Be specific about subject, style, colors and layout.', like: 'Telling a sign shop exactly what you want, instead of "make it look nice."', words: 'Text-to-image, style, upscale', try: 'Describe the same picture twice: once in 5 words, once in 40. Compare.',
      tools: [['Microsoft Designer', 'https://designer.microsoft.com/', 'Free, quick images and posts'], ['Ideogram', 'https://ideogram.ai/', 'Free plan, good with words in images'], ['Upscayl', 'https://github.com/upscayl/upscayl', 'Free, sharpens small images']] },
    { g: 'Make things', t: 'Video and voice', min: '3 min', plain: 'AI can cut clips, add captions, and read a script out loud in a natural voice.', like: 'A film crew and a narrator that fit in your phone.', words: 'Text-to-video, captions, voiceover', try: 'Use the Speech to text demo on the home page with a short voice memo.',
      tools: [['CapCut', 'https://www.capcut.com/', 'Free plan, auto captions'], ['ElevenLabs', 'https://elevenlabs.io/text-to-speech', 'Free plan, natural voices'], ['DaVinci Resolve', 'https://www.blackmagicdesign.com/products/davinciresolve', 'Free, full video editor']] },
    { g: 'Make things', t: 'Music and sound', min: '2 min', plain: 'Type a song idea and AI writes and sings it. Other tools clean up noisy recordings.', like: 'A studio band on call, plus a sound guy who removes the shop noise.', words: 'Text-to-music, stems, noise removal', try: 'Ask Suno for a 30-second country jingle about your business.',
      tools: [['Suno', 'https://suno.com/', 'Free plan, songs from a sentence'], ['Audacity', 'https://www.audacityteam.org/', 'Free, open-source audio editor'], ['Descript', 'https://www.descript.com/', 'Free plan, edit audio like text']] },
    { g: 'Make things', t: 'Writing and email', min: '2 min', plain: 'AI can draft, shorten, fix tone and check spelling. You stay the editor and make the final call.', like: 'A sharp office helper who drafts the letter, then you sign it.', words: 'Draft, tone, rewrite', try: 'Paste a rough email and ask: "Make this friendlier and half as long."',
      tools: [['Claude', 'https://claude.ai/', 'Free plan, strong writer'], ['Gemini', 'https://gemini.google.com/', 'Free, works with Gmail and Docs'], ['ChatGPT', 'https://chatgpt.com/', 'Free plan, quick rewrites']] },
    { g: 'Research', t: 'Research with sources', min: '3 min', plain: 'Some AI searches the web and shows where each fact came from, so you can check it.', like: 'A helper who brings back the receipts, not just the answer.', words: 'Citations, sources, search', try: 'Ask Perplexity a question, then open two of its sources and check them.',
      tools: [['Perplexity', 'https://www.perplexity.ai/', 'Free, answers with links'], ['NotebookLM', 'https://notebooklm.google.com/', 'Free, reads your sources'], ['Consensus', 'https://consensus.app/', 'Free plan, searches studies']] },
    { g: 'Research', t: 'Teach AI your documents', min: '3 min', plain: 'Give AI your own manuals or PDFs, and it answers from them instead of guessing.', like: 'Handing the new guy the actual install manual before the job.', words: 'RAG, knowledge base, upload', try: 'Upload one product manual to NotebookLM and ask it a question only the manual answers.',
      tools: [['NotebookLM', 'https://notebooklm.google.com/', 'Free, chat with your PDFs'], ['AnythingLLM', 'https://anythingllm.com/', 'Free, open source, runs locally'], ['Claude Projects', 'https://claude.ai/', 'Upload files to a project']] },
    { g: 'Build and automate', t: 'Skills', min: '3 min', plain: 'A skill is a saved set of instructions that teaches an assistant one job, so you don’t repeat yourself.', like: 'A laminated checklist taped inside the truck door.', words: 'Skill, instructions, template', try: 'Write down how you always want one task done, step by step. That list is the start of a skill.',
      tools: [['Agent skill library', 'classic.html?educationCategory=Agent%20skills#catalog', '1,190+ free skills on this site'], ['Claude skills', 'https://claude.ai/', 'Add skills to Claude'], ['Skill Seekers', 'https://github.com/yusufkaraaslan/Skill_Seekers', 'Turn docs into a skill']] },
    { g: 'Build and automate', t: 'Connectors (MCP)', min: '3 min', plain: 'A connector lets an assistant reach your stuff, like files, email or a calendar, with your permission.', like: 'An adapter plug that lets one tool power another.', words: 'MCP, connector, permission', try: 'Turn on one connector, like Google Drive, and ask the assistant to find a file by describing it.',
      tools: [['MCP connector list', 'classic.html?educationCategory=MCP%20servers#catalog', '5,400+ on this site'], ['Claude connectors', 'https://claude.ai/', 'Turn on in settings'], ['Official MCP servers', 'https://github.com/modelcontextprotocol/servers', 'Trusted starter connectors']] },
    { g: 'Build and automate', t: 'Automations', min: '3 min', plain: 'Set up "when this happens, do that" chains, like saving every invoice email to a folder, with AI steps in between.', like: 'A timer relay: when the door opens, the lights come on, every time.', words: 'Trigger, action, workflow', try: 'Write one chore as "When ___ happens, do ___." That is your first automation.',
      tools: [['Zapier', 'https://zapier.com/', 'Free plan, easiest start'], ['Make', 'https://www.make.com/', 'Free plan, visual builder'], ['n8n', 'https://n8n.io/', 'Free to self-host']] },
    { g: 'Build and automate', t: 'Agents', min: '3 min', plain: 'An agent is AI that takes steps on its own, such as searching, clicking and writing, until a task is done.', like: 'Sending a helper to the parts house with a list, instead of calling in every item yourself.', words: 'Agent, tool use, loop', try: 'Give an agent a small, low-risk job and read every step it took before trusting the result.',
      tools: [['Claude Code', 'https://www.anthropic.com/claude-code', 'Agent that builds software'], ['n8n', 'https://n8n.io/', 'Agent workflows you host'], ['OpenHands', 'https://github.com/All-Hands-AI/OpenHands', 'Free, open-source agent']] },
    { g: 'Build and automate', t: 'AI teams', min: '4 min', plain: 'An AI team (some call it an agent army or AI office) is several agents, each with one job, passing work to the next.', like: 'A crew: one surveys, one pulls wire, one tests, a foreman checks it all.', words: 'Multi-agent, crew, orchestrator', try: 'Sketch your team on paper: 3 helpers, one job each, and who checks the final work.',
      tools: [['n8n', 'https://n8n.io/', 'Visual agent workflows'], ['CrewAI', 'https://www.crewai.com/', 'Free, open source, role-based teams'], ['LangGraph', 'https://www.langchain.com/langgraph', 'Free, more control']] },
    { g: 'Build and automate', t: 'Build an app by describing it', min: '3 min', plain: 'Describe an app in plain words and AI builds a working first version. Then fix it one small change at a time.', like: 'Sketching the job on a napkin and having the shop fabricate it.', words: 'Vibe coding, prototype, deploy', try: 'Describe a simple tip calculator in 3 sentences and paste it into Bolt.new.',
      tools: [['Bolt.new', 'https://bolt.new/', 'Free plan, idea to website'], ['Lovable', 'https://lovable.dev/', 'Free plan, apps from a chat'], ['Replit', 'https://replit.com/', 'Free plan, build and host']] },
    { g: 'Build and automate', t: 'AI coding helpers', min: '3 min', plain: 'For people working with real code files: helpers that read your project, make changes, and explain them.', like: 'An apprentice who reads the whole print set before touching anything.', words: 'Repo, diff, terminal', try: 'Ask a coding helper to explain one file of a project in plain English before changing anything.',
      tools: [['Claude Code', 'https://www.anthropic.com/claude-code', 'Works in your project folder'], ['Aider', 'https://aider.chat/', 'Free, open source'], ['Cursor', 'https://cursor.com/', 'Free plan, AI code editor']] }
  ]
};

/* tiny helpers shared by pages */
window.TF.esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
window.TF.store = {
  get(k, d) { try { const v = localStorage.getItem('tf2-' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem('tf2-' + k, JSON.stringify(v)); } catch (e) {} }
};
/* image with gradient fallback: put files in v2/img/ with these names */
window.TF.pic = (file, cap) => `<div class="pic"><img src="img/${file}" alt="" loading="lazy" onerror="this.remove()"><span class="cap">${window.TF.esc(cap)}</span></div>`;
if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));

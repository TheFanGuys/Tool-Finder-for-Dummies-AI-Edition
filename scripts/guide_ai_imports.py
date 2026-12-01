"""Add simple first-use directions to retained AI imports lacking them."""
from pathlib import Path
import json
import re

root = Path(__file__).resolve().parents[1]
path = root / 'deep-library.json'
rows = json.loads(path.read_text())
counts = {}
for row in rows:
    if row.get('h'):
        continue
    cat, name, sub = row['c'], row['n'].strip(), row.get('s', '').strip()
    topic = sub.lower() if sub and sub.lower() not in {'other', 'links', 'miscellaneous'} else 'its main task'
    if cat == 'Maps & GeoJSON':
        # All curated Maps records already have tested, specific steps.
        raise AssertionError(f'Maps entry missing reviewed instructions: {name}')
    if cat in {'Agent skills', 'Claude Code (agents, commands, hooks)', 'Prompts & instructions'}:
        guide = (f'1. Open {name} and read its example and permissions. '
                 '2. Add its instructions to a compatible AI assistant using the project guide. '
                 f'3. Try one small {topic} task and check the assistant’s result before using it in a real project.')
    elif cat == 'AI agents':
        guide = (f'1. Open {name} and find the demo or setup guide. '
                 '2. Give the agent one small task and only the access it needs. '
                 '3. Review its actions and final result before letting it handle a larger task.')
    elif cat == 'AI tools & LLM apps' and (re.search(r'paper|article|history|ethic|critical|course|tutorial|learn|research', sub, re.I) or re.search(r'arxiv\.org|\.pdf(?:$|\?)', row['u'], re.I)):
        guide = (f'1. Open {name} and read the introduction or abstract. '
                 f'2. Look for the example, method, or key claim about {topic}. '
                 '3. Follow the cited source or exercise if you want to apply it.')
    elif cat == 'AI tools & LLM apps':
        guide = (f'1. Open {name} and check its current features and access terms. '
                 f'2. Find a demo or quick-start example for {topic}. '
                 '3. Try a small sample and inspect the result before uploading private material.')
    elif cat in {'Python', 'JavaScript', 'Dev tools, APIs & lists'}:
        guide = (f'1. Open {name} and read the README or documentation. '
                 f'2. Follow the smallest example related to {topic}. '
                 '3. Connect it to a test AI project and check the output before adding real data.')
    elif cat == 'Self-hosted apps':
        guide = (f'1. Open {name} and check its installation requirements. '
                 '2. Run its sample setup locally or on a test server. '
                 '3. Connect a test AI model or workflow as described in its documentation.')
    else:
        guide = (f'1. Open {name} and read its examples or setup guide. '
                 f'2. Try a small AI-related {topic} task. '
                 '3. Check the result and the terms before using it in a real project.')
    row['h'] = guide
    counts[cat] = counts.get(cat, 0) + 1
path.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n')
print('Added first-use directions:', counts)

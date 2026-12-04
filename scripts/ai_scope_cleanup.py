"""Keep the published AI Edition focused on AI and direct AI workflows.

Run on the full GitHub checkout; the large catalog must never pass through a
truncated contents API response. The removed spreadsheet dump is preserved in
git history, so a wrongly excluded record can be restored after review.
"""
from collections import Counter
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'deep-library.json'
AI_CATEGORIES = {
    'MCP servers', 'AI tools & LLM apps', 'Agent skills', 'AI agents',
    'Claude Code (agents, commands, hooks)', 'Prompts & instructions',
}
# Maps were individually curated for this site and support AI-assisted mapping.
CURATED_CATEGORIES = {'Maps & GeoJSON'}
AI_TERMS = re.compile(
    r'(?<![a-z])(?:ai|a\.i\.|artificial intelligence|machine learning|'
    r'deep learning|large language model|llm|generative|genai|gpt|chatgpt|'
    r'claude|gemini|copilot|openai|anthropic|hugging ?face|diffusion|'
    r'transformer|neural|rag|vector (?:database|search|store)|embedding|'
    r'prompt(?:ing)?|agentic|mcp|model context protocol|comfyui|ollama|'
    r'llama|langchain|autogen|pytorch|tensorflow|keras|computer vision|'
    r'speech to text|text to speech)(?![a-z])', re.I)


def ai_relevant(row):
    if row['c'] in AI_CATEGORIES | CURATED_CATEGORIES:
        return True
    return bool(AI_TERMS.search(' '.join(str(row.get(k, '')) for k in ('n', 'd', 's'))))


def main():
    rows = json.loads(DATA.read_text())
    kept, seen = [], set()
    removed = Counter()
    for row in rows:
        reason = None
        if not ai_relevant(row):
            reason = 'no clear AI use'
        elif len(row.get('d', '').strip()) < 13:
            reason = 'no useful description'
        elif row['u'].rstrip('/').lower() in seen:
            reason = 'duplicate URL'
        if reason:
            removed[(row['c'], reason)] += 1
            continue
        seen.add(row['u'].rstrip('/').lower())
        kept.append(row)
    DATA.write_text(json.dumps(kept, ensure_ascii=False, separators=(',', ':')) + '\n')

    page = ROOT / 'classic.html'
    html = page.read_text()
    start = html.index('<section class="expandedShelf"')
    end = html.index('</section>', start) + len('</section>')
    html = html[:start] + html[end:]
    html = html.replace('99,661 new links across 27 topics', 'AI-focused resources')
    page.write_text(html)

    deep_page = ROOT / 'deep-library.html'
    deep_page.write_text(deep_page.read_text().replace('more than 21,000 curated AI and open-source resources', 'AI-focused tools, skills, and resources'))
    readme = ROOT / 'README.md'
    readme.write_text(readme.read_text().replace('`deep-library.json` and `expanded-data/` contain the larger catalogs.', '`deep-library.json` contains the AI-focused imported catalog. The unrelated expanded spreadsheet export was removed from the published site.'))

    # The entire unreviewed broad spreadsheet export was labelled "Explore more
    # than AI" and has no defensible item-level AI review. Remove its public
    # route and data instead of passing generic coding links off as AI tools.
    for path in (ROOT / 'expanded-data').glob('*.json'):
        path.unlink()
    for name in ('expanded-library.html', 'expanded-meta.json', 'expanded-prompts.json'):
        (ROOT / name).unlink()

    report = ROOT / 'audit' / 'ai-scope-cleanup.md'
    report.write_text(
        '# AI Edition scope cleanup\n\n'
        'The 99,661-link expanded spreadsheet collection was removed from the '
        'public site because its broad software and hardware lists had not '
        'been reviewed for AI relevance. The main imported catalog was filtered '
        'using explicit AI terms or an AI-specific source category. The '
        'previous data remains recoverable from git history.\n\n'
        f'- Main imported entries before: {len(rows):,}\n'
        f'- Main imported entries after: {len(kept):,}\n'
        f'- Removed: {len(rows)-len(kept):,}\n'
        '- Featured records are unchanged in this pass; their non-AI support '
        'tools still need an individual workflow review.\n'
        '- Remaining entries are **not** all link-verified or individually '
        'illustrated. Generic steps and simulated previews remain on many '
        'large-category cards.\n\n'
        '## Remaining by source category\n\n'
        + ''.join(f'- {cat}: {count:,}\n' for cat, count in Counter(r['c'] for r in kept).most_common())
        + '\n## Removed by category and reason\n\n'
        + ''.join(f'- {cat}: {reason}: {count:,}\n' for (cat, reason), count in sorted(removed.items()))
    )
    print(f'Kept {len(kept):,} of {len(rows):,} imported entries; removed expanded collection.')


if __name__ == '__main__':
    main()

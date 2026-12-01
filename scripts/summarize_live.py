"""Summarize all completed HTTP shards without guessing at blocked destinations."""
import collections
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
out=root/'audit';results={}
for p in sorted(out.glob('live-shard-*.json')):
    results.update(json.loads(p.read_text()))
counts=collections.Counter(x['status'] for x in results.values())
codes=collections.Counter(str(x.get('http') or x.get('error') or 'unknown') for x in results.values())
broken={url:x for url,x in results.items() if x['status']=='broken'}
redirects={url:x['final'] for url,x in results.items() if x.get('final') and x['final'].rstrip('/')!=url.rstrip('/') and x['status']=='responded'}
(out/'broken-links.json').write_text(json.dumps(broken,ensure_ascii=False,indent=2)+'\n')
(out/'redirects.json').write_text(json.dumps(redirects,ensure_ascii=False,indent=2)+'\n')
summary=json.loads((out/'summary.json').read_text())
total=summary['total_records']
lines=['# Live destination check','',f'HTTP attempts: **{len(results):,} of {total:,}** catalog records.',f'Responded: **{counts["responded"]:,}**; confirmed 404/410 after GET fallback: **{counts["broken"]:,}**; blocked, timed out, or otherwise inconclusive: **{counts["unverified"]:,}**.','',f'URLs with a responding redirect: **{len(redirects):,}**. Redirects are listed in [redirects.json](redirects.json) for review; they are not automatically substituted.','',f'Confirmed 404/410 responses are listed in [broken-links.json](broken-links.json). A 404 can still be a temporary or access-dependent response, so review a replacement before changing the catalog.','', '## HTTP responses', '', '| Response | Count |','| --- | ---: |']
lines.extend(f'| {code} | {n:,} |' for code,n in codes.most_common(30))
lines+=['','An HTTP response only tests availability at check time. It does not validate descriptions, categories, instructions, images, safety, or whether another website uses the tool. A 403, 429, timeout, or anti-bot response is inconclusive.','']
(out/'RESULTS.md').write_text('\n'.join(lines))
print('\n'.join(lines[:4]))

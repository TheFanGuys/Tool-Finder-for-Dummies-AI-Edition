"""Individual examples and first steps for Agent skills 325–349."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'Digidai/product-manager-skills':('Use a product-management framework to compare two roadmap options.','Read the skill catalog and choose one decision framework. Supply goals and evidence, check metric formulas, and review tradeoffs before committing a roadmap.'),
'dmoshehun-prog/learn-from-materials':('Build an interactive learning page from a short public document.','Read supported source formats and citation behavior. Import one non-sensitive lesson, try its questions, and verify each answer against the original pages.'),
'dreammis/alipay-upload':('Prepare a video post for an Alipay Life Services test profile.','Read account and media requirements. Use a draft clip, inspect category, caption and thumbnail, and confirm the destination before publishing.'),
'dreammis/baijiahao-upload':('Prepare a Baijiahao video draft from a sample clip.','Read platform login and upload steps. Check title, category and rights in a test draft, preview the post, and verify any publication result in the account.'),
'dreammis/bilibili-upload':('Stage a video for Bilibili with the right category.','Read the uploader’s session and category rules. Use a rights-cleared test clip, preview cover and subtitles, and inspect the destination before submission.'),
'dreammis/dayu-upload':('Draft a Dayuhao article and matching short video.','Read supported content types and required fields. Use sample media, inspect title and category, and verify the account and final preview before posting.'),
'dreammis/douyin-upload':('Prepare a Douyin short video with a clear caption.','Read authentication and video requirements. Use a test draft, preview vertical framing and text, and confirm the selected account before publication.'),
'dreammis/facebook-upload':('Stage a Facebook profile video or image post.','Read session and media-type requirements. Use a non-sensitive sample, check audience and caption in preview, and confirm the exact profile before submitting.'),
'dreammis/hupu-upload':('Prepare a short Hupu video post.','Read the platform-specific upload instructions. Use a rights-cleared test clip, inspect title, category and thumbnail, and verify the destination account before publishing.'),
'dreammis/instagram-upload':('Stage an Instagram Reel with its cover and caption.','Read the Reel versus carousel upload flows. Use a test clip, preview crop and audio, check account and audience, and verify posting only after review.'),
'dreammis/kuaishou-upload':('Prepare a Kuaishou video or image-text draft.','Read file format and session requirements. Try a sample draft, inspect sequence and caption, and confirm the account before submission.'),
'dreammis/meta-upload':('Schedule a sample post for a Facebook Page.','Read Pages permissions and scheduling workflow. Use a draft image or video, check Page, time zone and audience, then verify the scheduled item in the Page.'),
'dreammis/social-auto-upload':('Choose the right uploader for two social platforms.','Read its supported-platform table and shared CLI setup. Test a draft on disposable accounts, inspect platform-specific fields, and confirm each account separately before posting.'),
'dreammis/tencent-upload':('Stage a video for WeChat Channels.','Read login and scheduling requirements. Use a test clip, inspect cover, caption and schedule in the preview, and confirm the channel before release.'),
'dreammis/tiktok-upload':('Prepare a TikTok clip through its Chrome-based uploader.','Read browser session and media prerequisites. Use a draft clip, preview caption and privacy setting, and verify the selected account before submitting.'),
'dreammis/weibo-upload':('Prepare a Weibo video draft using the repository’s uploader.','Read the Weibo-specific route rather than the general platform list. Check login, media length, title and audience, then verify the post in the target account.'),
'dreammis/xiaohongshu-upload':('Stage an image-text post for Xiaohongshu.','Read image and video flows. Use rights-cleared sample assets, inspect sequence, caption and cover, and confirm the selected account before publication.'),
'dreammis/xueqiu-upload':('Draft a long-form Xueqiu article for a test account.','Read article formatting and session requirements. Use non-sensitive sample text, inspect citations and preview, and confirm the account before posting.'),
'dreammis/youtube-upload':('Prepare a YouTube upload with a title and thumbnail.','Read authentication and scheduling steps. Use a short rights-cleared test clip, review visibility, audience and description, then verify the resulting video in YouTube Studio.'),
'dreammis/zhihu-upload':('Draft a Zhihu article or video with source links.','Read the article versus video workflow. Use a sample draft, check formatting, images and source attribution, and inspect the target account before publishing.'),
'drogers0/github-image-upload':('Attach a test screenshot to a GitHub issue.','Read supported file sizes and authentication. Use a disposable issue, upload one non-sensitive image, open the resulting attachment, and verify visibility before using it in a private thread.'),
'duckdb/attach-db':('Ask an assistant to inspect a local DuckDB test database schema.','Read the attach workflow. Attach a disposable database file, list tables and column types, run a small read-only query, and detach when finished.'),
'duckdb/duckdb-docs':('Find current DuckDB guidance for reading a Parquet file.','Read documentation search and result format. Search a precise feature, open the official page, and test its example against your installed DuckDB version.'),
'duckdb/install-duckdb':('Install a pinned DuckDB CLI in a disposable environment.','Read version and extension management steps. Choose an official release, verify the installed version, add only a needed extension, and run a test query.'),
'duckdb/query':('Summarize a small CSV with DuckDB SQL.','Read query and file-access rules. Run a read-only count and grouping against a sample file, compare results with source rows, and check types and null handling.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0325-0349.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

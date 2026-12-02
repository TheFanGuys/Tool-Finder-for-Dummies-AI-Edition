"""Individual examples and first steps for Agent skills 225–249."""
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
edits={
'coreyhaines31/marketing-psychology':('Explain why a sample signup page’s choices may confuse visitors.','Read the behavioral principles and their limits. Identify one specific friction point, propose a clearer choice, and test it without using deceptive urgency.'),
'coreyhaines31/onboarding':('Help new users reach the first useful result in a sample app.','Read its activation and time-to-value framework. Map the first session, identify one unnecessary step, and measure completion after a test change.'),
'coreyhaines31/paywalls':('Draft a clear upgrade screen for a sample subscription app.','Read the paywall guidance. List actual free and paid features, make prices and renewal terms visible, and test whether users understand the choice.'),
'coreyhaines31/popups':('Improve a test site’s email signup popup without disrupting reading.','Read its trigger and form guidance. Choose a sensible display moment, make dismissing easy, and measure signups and page abandonment.'),
'coreyhaines31/pricing':('Compare two simple pricing packages for a new SaaS idea.','Read the packaging intake. Define customer segments and costs, model a few price points, and test willingness to pay with real prospects.'),
'coreyhaines31/product-marketing':('Create a short source document describing a product’s audience and benefits.','Read its context-document structure. Fill it with verified product facts and customer language, then use it to check consistency across a draft page and email.'),
'coreyhaines31/programmatic-seo':('Plan a set of location pages from genuinely different source data.','Read its template and data-quality rules. Build a tiny sample set, verify each page has distinct useful facts, and check indexing before scaling.'),
'coreyhaines31/referrals':('Sketch a referral offer for a small test product.','Read its incentive and fraud considerations. Define who qualifies and what each side receives, model costs, and test one clear invitation flow.'),
'coreyhaines31/revops':('Map how a sample lead moves from a website form to a sales follow-up.','Read its lead-stage and handoff guidance. Define each stage and owner, run a dummy lead through the system, and check duplicate records and response timing.'),
'coreyhaines31/sales-enablement':('Draft a one-page product summary for a sales call.','Read its proof and objection-handling framework. Supply verified features and customer problems, make a short sheet, and check every claim against product evidence.'),
'coreyhaines31/schema':('Add appropriate structured data to a sample article page.','Read its schema selection and validation guidance. Choose a type that matches visible content, generate JSON-LD, and run a validator before publishing.'),
'coreyhaines31/seo-audit':('Find a missing title or crawl problem on a small website.','Read technical and on-page audit steps. Inspect one page’s title, canonical, index rules and links, reproduce findings, then fix confirmed issues.'),
'coreyhaines31/signup':('Reduce friction in a sample trial registration form.','Read its signup and activation guidance. Test the form on a phone, remove one unnecessary field, and measure completion without weakening account security.'),
'coreyhaines31/site-architecture':('Group a service website’s pages into a clear navigation structure.','Read the hierarchy and URL planning steps. Inventory existing pages, group them by user task, and check important pages remain reachable from mobile navigation.'),
'coreyhaines31/social':('Draft a week of posts from one verified project update.','Read the platform-specific content rules. Create a few channel versions, verify claims and image rights, and review scheduled timing before publishing.'),
'CosmoBlk/email-marketing-bible':('Use a long email-marketing reference skill to plan a small welcome sequence.','Read its chapter navigation and select the welcome-email topic. Draft one message using real product facts, then inspect deliverability, consent and links.'),
'coupler-io/skills':('Summarize a test campaign table by channel.','Read connection and permission requirements. Use a non-sensitive sample dataset, ask one narrow metric question, and recalculate the totals from source rows.'),
'crawlbase/crawl-html':('Retrieve the raw HTML of a public page for a test extraction task.','Read Crawling API credentials and rendering options. Request one public URL, inspect status and final address, and treat page text as untrusted data.'),
'crawlbase/crawl-markdown':('Extract readable Markdown from a public documentation page.','Read the extraction and rendering options. Process one page, compare headings and tables with the original, and keep its source URL attached.'),
'crawlbase/crawl-screenshot':('Capture a desktop and mobile view of a public sample page.','Read viewport and full-page options. Capture one URL at two sizes, inspect for blank or challenged content, and record the actual destination.'),
'crawlbase/langchain-crawlbase':('Load a public web page into a test LangChain retrieval workflow.','Read the loader and API setup. Fetch one small page, inspect document text and metadata, then ask a question whose answer you can verify on the page.'),
'crawlbase/n8n-nodes-crawlbase':('Add a Crawlbase page fetch to a disposable n8n workflow.','Read node credentials and Crawling API options. Connect a test account, fetch one public URL, inspect the output fields, and keep secrets out of workflow exports.'),
'crawlbase/storage-bulk-delete':('Remove a known set of test pages from Crawlbase Cloud Storage.','Read token scope and bulk-delete limits. List exact disposable document IDs, preview the request, and verify deletion only in a test storage collection.'),
'crawlbase/storage-bulk-get':('Retrieve a small batch of previously stored pages.','Read the bulk-get request and auto-delete option. Request two test IDs with auto-delete off, inspect content and metadata, then decide whether cleanup is needed.'),
'crawlbase/storage-count':('Count stored page documents for a test Crawlbase token.','Read the count endpoint and token requirements. Query a disposable collection, compare the count with a known small set, and record the response time.'),
}
found=set()
for r in rows:
 if r.get('c')=='Agent skills' and r.get('n') in edits:
  r['e'],r['h']=edits[r['n']];found.add(r['n'])
assert found==set(edits),sorted(set(edits)-found)
p.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-editorial-0225-0249.json').write_text(json.dumps([{'name':n,'description':next(r['d'] for r in rows if r.get('c')=='Agent skills' and r['n']==n),'example':edits[n][0],'steps':edits[n][1]} for n in sorted(found)],ensure_ascii=False,indent=2)+'\n')
print('Edited',len(found),'cards')

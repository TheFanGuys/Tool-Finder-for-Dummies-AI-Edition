"""Add authentic captures from sites the basic headless browser could not access."""
import io,json,re,urllib.request
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
p=root/'index.html';html=p.read_text();m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S)
rows=json.loads(m.group(2));shots=[{"name":"AI Tools Directory by Futurepedia","url":"https://storage.googleapis.com/firecrawl-scrape-media/screenshot-326b43a9-5e3a-45f9-a313-31a1829ad96f.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796788996&Signature=SextZqslAi%2Bct6jo8riGdVHCmS%2BXWtJzgFwvlc3zoGKia0CjLvCQD%2FdIS4WZ4sUjWuB6oqBe42NttJupp98L9ogcAaETtwV2zYNrnGvI0QcMYnCkBI8ScJhvTGKTV4qwi5BKyjTec4QyzGiq4Hj1r0wShRscQhCW9ey5dP1awYzwWm822wWwUfFgMoXs6K6%2FbQhievwxnqwCWWeNMcMCwnGGu9GNPreZDyH7DUxEw7wnFxEid38DZeHabWpMlyiKz84bDzmBhdImgjVqVvqEh4WHloQZt6qb31B6rBdawYJ113UtxvzBqqLTFqNOyBIUwvoAFgIOcon7G1fGlV5RYA%3D%3D","source":"https://www.futurepedia.io/"},{"name":"There’s An AI For That","url":"https://storage.googleapis.com/firecrawl-scrape-media/screenshot-5b34bb07-5531-4a78-b11b-4d17bc109f4b.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796789002&Signature=wGva0kHVBgIZ%2FRc5aIiM2iun6V0BNdg2iIIApm1QVUKTQybDCSrWioEkd6RdI0%2F%2BlyidoJTTIAVr5SeuBiMaNYy4NWhghPKwKKAeQr0vWHCWdswYy9gWk2A3VCr2iWfQvcg49ruWMUKQj1kEwsOk9fsm0Roz08EzWlCPrIWr6br%2B%2BYIEqMa0osSpOop8RoIJEXgn7zM8TgJnGdE0NiXQq%2FYKLFdwDhQiw9BnPzcV5mfnAOWprRb9LS0yB32r6zYGF95YVqt3KfqicR7c7SuUbiWm7KJ5r2NB62G3tJju03nodh%2FexmPkuEj%2FLGT7j5WZ%2B%2Fh%2B8E4EqBeqHu9r1KDSLQ%3D%3D","source":"https://theresanaiforthat.com/"},{"name":"Product Hunt AI","url":"https://storage.googleapis.com/firecrawl-scrape-media/screenshot-77a1cddb-1484-4873-8a93-d1d2346c1ced.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796789008&Signature=VCvHjFEQb8ppcwZsm3ZrvOAoFX2EUB49lsUUYM%2FCDonOBuuSV2iMvrtMp2KCeYLsipEGOsPekBfSK1V3TG6EnS9DKD4pG18IVT%2Fj84B9GfdPY6QsZmHm0bkH0d%2B0Fa8eug23pgzAIZh7%2FLrSmmb8Kz0t0w2XBW%2FVCmmpaZgwUuPO%2BStmkWlUhH8aZsvmsBEuEIfaZwOUw0IDsS1L3mksd1%2BNWaudTwpqySn0cY3aKzA65f2SGqUx%2FV7h0tr4O35PrDPOhaMrWe65ZLpp%2B0LLWxG3kP%2FiueQZYredMcaOXlBTLgFME4gE8n8SRvj7l2iMhUvadYcYaEAmsrdz7dAIbg%3D%3D","source":"https://www.producthunt.com/topics/artificial-intelligence"}]
for item in shots:
 r=next(v for v in rows if v['category']=='Discover' and v['name']==item['name'])
 req=urllib.request.Request(item['url'],headers={'User-Agent':'Mozilla/5.0'})
 raw=urllib.request.urlopen(req,timeout=45).read()
 im=Image.open(io.BytesIO(raw)).convert('RGB');im.thumbnail((960,690))
 assert im.width>=500 and im.height>=300,(item['name'],im.size)
 dest=root/r['preview'];dest.parent.mkdir(parents=True,exist_ok=True);im.save(dest,'WEBP',quality=82,method=6)
 r.pop('imagePending',None)
 r['accessNote']='Actual source-page screenshot captured by Firecrawl at review time from '+item['source']+'. Site content can change.'
 print(item['name'],im.size,dest.stat().st_size,flush=True)
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):];p.write_text(html)

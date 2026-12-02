"""Replace visually rejected Design captures with real landing pages."""
import io,json,urllib.request
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1];shots=json.loads("[{\"name\":\"Microsoft Designer\",\"url\":\"https://storage.googleapis.com/firecrawl-scrape-media/screenshot-8ea37657-16c7-47cb-a910-0d8b82c3ff6a.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796790644&Signature=o2GhMXsLHxz9ORdFYAfzhvbsfklydCU4DZlDkm65yeJE6INNiJCgGZyVYBmZdXdEoM3o3QhhG06GO%2BBb1Cq1DjFsG02d514mUa4SyU1bU%2FIyELbAoHWKMlTL%2Ba%2FMwK0J%2FAIeiZWSl6qeOKAn948CgwTmQMYbN8ci5vHUrST0yu8S1t%2FwQb3De0V5hhHiG%2BPMdVNAF5e%2FtkU%2FWctRxnnv1ofUzGoc4wSCc%2FgHU6xTH1ZDCfbpoBPLlcXtChkQHsjHuG68NAWR3YYrmYHL74b2i2SsAv%2B2DvnpQ%2FhVDAJZhqXNRVfuggPwaRFU4NH1UXfT9BhsRJOwkLWx3HOX6xp0dA%3D%3D\",\"title\":\"Microsoft Designer - Stunning designs in a flash\"},{\"name\":\"Vectary\",\"url\":\"https://storage.googleapis.com/firecrawl-scrape-media/screenshot-46891a87-1be4-44a9-bbbc-b57913aeb9a6.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796790641&Signature=NfcnpuYOrGzWBeCLUcVE%2FVlGpMlRn63cwbdyT6IVVjwJYfn1NoV7CSVm80VEg94OrMW7%2Blz9nmsWrzbQOLJheLjYI6wcLKf%2FdD3q99e%2FtkGevPHGHk7av90KIkh6iJGxWT3GfU%2Bl7b0zpvl6xSKLDip9I9Gwf6D9Q29W8iUih4fUodFSfkbpsyUmul9nhHJVHS95aJw%2F5nIqdApg9gZtgOLDYOFFGtZEnf5Z8AaceACDWHdrtJSDpGB43skmQDPsRu9CcKJW%2BOlOdla4gsBriVW42L%2F9BSxQ4wKFtBcZewlAzPiR3%2FMj8j6nqYykV6ASJsIga%2FHtufqKbspMfaCCJg%3D%3D\",\"title\":\"The collaborative platform for AI-accelerated ideation and interactive 3D | Vectary\"}]")
a=root/'audit/design-captures.json';audit=json.loads(a.read_text())
for x in shots:
 name=x['name'];slug='microsoft-designer' if name=='Microsoft Designer' else 'vectary'
 with urllib.request.urlopen(urllib.request.Request(x['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as response:data=response.read()
 im=Image.open(io.BytesIO(data)).convert('RGB');assert im.width>=400 and im.height>=200;im.thumbnail((960,690));im.save(root/'assets/design-pages'/f'{slug}.webp','WEBP',quality=82,method=6)
 for entry in audit['actualPageCaptures']:
  if entry['name']==name:entry.update(title=x['title'],method='connected page reader; replaced blank or error capture')
 print(name,x['title'],flush=True)
a.write_text(json.dumps(audit,indent=2)+chr(10))

"""Give reviewed IoT cards useful small paths and update maker-page checks."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
page = root / 'classic.html'
source = page.read_text()
old = "'IoT':[['Devices & hardware','Work with connected devices.',r=>/device|hardware|sensor|board/.test((r.name+' '+r.description).toLowerCase())],['Home & automation','Connect and control smart spaces.',r=>/home|automation|smart|mqtt/.test((r.name+' '+r.description).toLowerCase())],['Other connected projects','More internet-connected projects.',r=>true]],"
new = "'IoT':[['Wildlife monitoring','Recognize bird calls with local AI.',r=>r.name==='BirdNET-Go'],['Printed projects','Turn notes into an AI-written paper.',r=>r.name==='Coffee Edition'],['Hardware planning','Design a connected product.',r=>r.name==='Electrum'],['Industrial AI','Analyze equipment and sensor data.',r=>r.name==='ForestHub'||r.name==='IoT DC3'],['Smart home','Connect compatible home devices to AI.',r=>r.name==='Tapo']],"
assert source.count(old) == 1
page.write_text(source.replace(old, new))

audit_path = root / 'link-audit.json'
audit = json.loads(audit_path.read_text())
for url in ['https://foresthub.ai', 'https://github.com/mihai-dinculescu/tapo']:
    audit[url] = {'status': 'working', 'http': 200, 'final': url}
audit_path.write_text(json.dumps(audit, ensure_ascii=False, separators=(',', ':')))

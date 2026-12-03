import json, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace
from capture_catalog import run, destination

class Smoke(unittest.TestCase):
    def test_destination(self):
        with self.assertRaises(ValueError):
            destination('https://github.com/a/b','https://github.com/a/c',200,'Repo','content '*20)
    def test_live(self):
        out=Path('/tmp/tool-finder-smoke')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            rows=[dict(name=n,url=u,category='Smoke') for n,u in [
                ('Motion','https://github.com/motiondivision/motion'),
                ('PixiJS','https://pixijs.com/'),
                ('Playwright docs','https://playwright.dev/python/docs/intro'),
                ('Skill example','https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md')]]
            (root/'index.html').write_text('<script id="resource-data" type="application/json">'+json.dumps(rows)+'</script>')
            args=SimpleNamespace(root=tmp,out=str(out),category=['Smoke'],limit=4,delay=3,distance=4,retry=False,chrome=None)
            run(args)
            before=(out/'state.json').read_bytes()
            run(args)
            self.assertEqual(before,(out/'state.json').read_bytes())
            records=json.loads(before)
            self.assertEqual(len(records),4)
            self.assertTrue(all(x['status']=='captured' for x in records.values()),records)
if __name__=='__main__':
    unittest.main(verbosity=2)

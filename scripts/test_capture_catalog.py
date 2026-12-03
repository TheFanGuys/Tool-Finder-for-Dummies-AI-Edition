import json, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace
from capture_catalog import run, destination, load, fingerprint, digest
from PIL import Image
from validate_completion import validate
from validate_capture_stage import check

class Smoke(unittest.TestCase):
    def test_destination(self):
        with self.assertRaises(ValueError):
            destination('https://github.com/a/b','https://github.com/a/c',200,'Repo','content '*20)
    def test_import_and_validator(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'index.html').write_text('<script id="resource-data">[]</script>')
            (root/'deep-library.json').write_text(json.dumps([dict(n='Example',u='https://example.com',c='Learning',i='assets/test.webp')]))
            self.assertEqual(load(root)[0]['preview'],'assets/test.webp')
            (root/'assets').mkdir()
            im=Image.new('RGB',(100,100),'red')
            im.save(root/'assets/test.webp')
            self.assertEqual(fingerprint(im),fingerprint(im.copy()))
            row=dict(name='Example',url='https://example.com',image='assets/test.webp',first_step='Read the official instructions and run a small test.',description='A representative test resource with a unique explanation.',main_category='Learning',source='imported',current_http_check='responded',example_site='')
            report=validate([row,row.copy()],root,{})
            self.assertEqual(report['affected'],2)
            self.assertIn('duplicate_image_bytes',report['entries'][0]['failures'])
            self.assertIn('missing_current_review_evidence',report['entries'][0]['failures'])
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
            (root/'assets').mkdir()
            Image.new('RGB',(100,100),'blue').save(root/'assets/protected.webp')
            protected=(root/'assets/protected.webp').read_bytes()
            (root/'audit').mkdir()
            (root/'audit/protected.json').write_text(json.dumps([dict(name='Protected',url='https://example.com',image='assets/protected.webp',status='captured')]))
            rows.insert(0,dict(name='Protected',url='https://example.com',category='Smoke',preview='assets/protected.webp'))
            (root/'index.html').write_text('<script id="resource-data">'+json.dumps(rows)+'</script>')
            run(args)
            self.assertEqual(protected,(root/'assets/protected.webp').read_bytes())
            before=(out/'state.json').read_bytes()
            run(args)
            self.assertEqual({k:v for k,v in json.loads(before).items() if v['status']=='captured'},{k:v for k,v in json.loads((out/'state.json').read_bytes()).items() if v['status']=='captured'})
            records=json.loads(before)
            self.assertEqual(len(records),5)
            self.assertEqual(sum(x['status']=='captured' for x in records.values()),4,records)
            self.assertEqual(sum(x['status']=='preserved_verified' for x in records.values()),1,records)
            inventory=[dict(name=r['name'],url=r['url'],image=r.get('preview',''),first_step='',description='',main_category=r['category'],source='main',current_http_check='',example_site='') for r in rows]
            report=check(root,out,inventory)
            self.assertEqual(len(report['matched_proposals']),4)
            self.assertEqual(report['unmatched_capture_count'],0)
            self.assertTrue(all(not x['editorialApproved'] for x in report['matched_proposals']))
            (out/'validator-proposals.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':
    unittest.main(verbosity=2)

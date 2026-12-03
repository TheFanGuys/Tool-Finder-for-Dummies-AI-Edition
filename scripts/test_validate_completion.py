import tempfile, unittest
from pathlib import Path
from validate_completion import validate
class Test(unittest.TestCase):
 def test_failures(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d); (root/'assets').mkdir(); (root/'assets/a.png').write_bytes(b'same'); (root/'assets/b.png').write_bytes(b'same')
   def row(n,i): return dict(name=n,url='https://example.com/'+n,description='A sufficiently detailed description for '+n,first_step='Open '+n+' and read its example and permissions',image=i,source='imported',main_category='Agent skills',current_http_check='not checked')
   rows=[row('Alpha','assets/a.png'),row('Beta','assets/b.png'),row('Gamma','assets/missing.png')]; report=validate(rows,root,{})
   c=report['categories']['Agent skills']['counts']; self.assertEqual(report['affected'],3); self.assertEqual(c['duplicate_image_bytes'],2); self.assertEqual(c['missing_image_file'],1); self.assertEqual(c['generic_instructions'],3); self.assertEqual(c['duplicate_instructions'],3); self.assertEqual(c['unverified_link'],3); self.assertEqual(c['missing_current_review_evidence'],3)
if __name__=='__main__': unittest.main()

from pathlib import Path
import copy,hashlib,json,unittest,sys
from import_nirf import import_table,validate_record,official,sql_for
ROOT=Path(__file__).resolve().parent
REGIONS=json.loads((ROOT/'regions.json').read_text(encoding='utf8'));DATA=json.loads((ROOT/'colleges.json').read_text(encoding='utf8'))
class ImportTests(unittest.TestCase):
 def test_all_regions(self):
  self.assertEqual(len(REGIONS),36);self.assertEqual(sum(r['kind']=='state' for r in REGIONS),28);self.assertEqual(sum(r['kind']=='union-territory' for r in REGIONS),8)
 def test_reproducible_import(self):
  generated=import_table(ROOT/'sources/nirf-2025-engineering-excerpt.html',2025,'Engineering','https://www.nirfindia.org/nirfpdfcdn/2025/pdf/Report/IR2025_Report.pdf','2026-12-14',json.loads((ROOT/'enrichment.json').read_text(encoding='utf8')))
  self.assertEqual(generated,DATA);self.assertEqual(len(DATA),100);self.assertEqual(sum(c['ranking']['rank']==67 for c in DATA),2)
 def test_missing_fields_and_puducherry_alias(self):
  self.assertTrue(any(c['website'] is None and not c['courses'] for c in DATA));self.assertTrue(any(c['region_id']=='puducherry' for c in DATA));self.assertNotIn('jammu',[r['id'] for r in REGIONS])
 def test_unverified_enrichment_rejected(self):
  original=next(c for c in DATA if c['name']=='Indian Institute of Technology Madras')
  for change in ['region','ownership','fee','source']:
   c=copy.deepcopy(original)
   if change=='region':c['region_id']='fake'
   if change=='ownership':c['sources'].pop('ownership')
   if change=='fee':c['courses'][0]['fee'].pop('academic_year')
   if change=='source':c['sources']['identity']['url']='https://untrusted.example/college'
   with self.assertRaises((AssertionError,KeyError)):validate_record(c,{r['id'] for r in REGIONS})
 def test_unranked_records_need_no_invented_rank(self):
  c=copy.deepcopy(DATA[0]);c['ranking']=None
  self.assertIsNone(validate_record(c,{r['id'] for r in REGIONS})['ranking'])
 def test_source_urls_and_sql_escaping(self):
  for url in ['http://www.nirfindia.org/','https://nirfindia.org.evil.test/','https://key@iitm.ac.in/']: 
   with self.assertRaises(AssertionError):official(url)
  self.assertIn("''",sql_for([{'name':"Student's college"}]))
if __name__=='__main__':
 result=unittest.main(exit=False)
 if not result.result.wasSuccessful():sys.exit(1)
 manifest={'records':len(DATA),'regions':len(REGIONS),'states':28,'unionTerritories':8,'year':2025,'category':'Engineering','fieldsNotInferred':True,'files':{str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'regions.json',ROOT/'colleges.json',ROOT/'enrichment.json',ROOT/'sources/nirf-2025-engineering-excerpt.html']}}
 (ROOT.parent/'qa/college-data-build.json').write_text(json.dumps(manifest,indent=2)+'\n')

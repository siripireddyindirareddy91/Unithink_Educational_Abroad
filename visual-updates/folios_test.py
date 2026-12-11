"""Every route keeps its business content, controls, IDs, gates and scripts."""
from pathlib import Path
from collections import Counter
import json,re,unittest
from compositions_test import Semantics
from compositions import Nodes
from folios import apply
ROOT=Path(__file__).resolve().parent.parent
ROUTES=json.loads((ROOT/'responsive/routes.json').read_text())
LAYOUTS={x['route']:x['layout'] for x in json.loads((ROOT/'stitch-layouts/route-screen-map.json').read_text())}
class FolioContracts(unittest.TestCase):
 def test_every_route_preserves_content_controls_and_scripts(self):
  for route,record in ROUTES.items():
   with self.subTest(route=route):
    before=(ROOT/record['source']).read_text(encoding='utf8');after,report=apply(before,route,LAYOUTS[route]);a,b=Semantics(before),Semantics(after)
    self.assertEqual(a.fields,b.fields);self.assertEqual(a.forms,b.forms)
    old,new=Counter(a.words),Counter(b.words)
    for value,count in old.items():self.assertGreaterEqual(new[value],count,value[:100])
    for value,count in Counter(a.ids).items():self.assertEqual(Counter(b.ids)[value],count,value)
    self.assertEqual(re.findall(r'<script\b[^>]*>.*?</script>',before,re.S),re.findall(r'<script\b[^>]*>.*?</script>',after,re.S))
    self.assertEqual(apply(after,route,LAYOUTS[route])[0],after)
    self.assertTrue(report['composition']);self.assertIn('data-page-folio=',after)
    for node in Nodes(after).nodes:
     if node['tag']=='a' and node['attrs'].get('href','').startswith('#folio-'):
      self.assertIn(node['attrs']['href'][1:],b.ids)
 def test_dashboard_navigation_stays_inside_original_gate(self):
  for route in ['/portal','/partner']:
   source=(ROOT/ROUTES[route]['source']).read_text(encoding='utf8');result,_=apply(source,route,LAYOUTS[route]);nodes=Nodes(result)
   dash=next(n for n in nodes.nodes if 'data-dash' in n['attrs'])
   nav=nodes.find(cls='folio-rail');self.assertTrue(dash['start']<nav['start']<dash['end'])
   original=next(n for n in Nodes(source).nodes if 'data-dash' in n['attrs'])
   self.assertEqual('hidden' in original['attrs'],'hidden' in dash['attrs'])
 def test_calculator_forms_and_results_have_separate_stages(self):
  for route in ['/tools/college-predictor','/tools/admit-chance-predictor','/tools/study-abroad-cost-calculator','/tools/education-loan-emi-calculator']:
   source=(ROOT/ROUTES[route]['source']).read_text(encoding='utf8');result,_=apply(source,route,LAYOUTS[route]);nodes=Nodes(result)
   inputs=nodes.find(cls='folio-workbench-input');outputs=nodes.find(cls='folio-workbench-output')
   self.assertLessEqual(inputs['end'],outputs['start']);self.assertIn('<form',nodes.raw(inputs))
if __name__=='__main__':unittest.main()

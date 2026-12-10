"""Meaningful presentation contracts complement the unchanged per-route preservation suite."""
from pathlib import Path
import sys,json,unittest
from html.parser import HTMLParser
sys.path.insert(0,str(Path(__file__).resolve().parent))
from layouts import mapping,apply,ROOT
class LayoutContracts(unittest.TestCase):
 def test_all_routes_have_existing_reference(self):
  routes=json.loads((ROOT/'responsive/routes.json').read_text())
  for route in routes:
   m=mapping(route)
   self.assertTrue((ROOT/'references/stitch'/m['screen']/'code.html').is_file(),route)
   if m['layout']!='home':self.assertIn('[data-stitch-layout="'+m['layout']+'"]',(ROOT/'stitch-layouts/layouts.css').read_text())
 def test_exact_matches_are_explicit(self):
  for r,layout in [('/services/career-clarity','career'),('/study-in-india','india'),('/research-paper','research'),('/tools/college-predictor','college'),('/gallery','gallery'),('/portal','student'),('/partner','partner')]:
   self.assertEqual(mapping(r)['layout'],layout);self.assertEqual(mapping(r)['match'],'direct')
 def test_unprovided_detail_screen_is_not_claimed_as_exact(self):
  self.assertEqual(mapping('/study-abroad/germany')['match'],'derived')
 def test_wrapper_balance_and_separate_evaluation_form(self):
  class Stack(HTMLParser):
   def __init__(self):super().__init__();self.stack=[];self.errors=[];self.form_in_intro=False
   def handle_starttag(self,tag,attrs):
    d=dict(attrs)
    if tag=='form' and d.get('class')=='pe-form':self.form_in_intro=any(a.get('class')=='stitch-evaluation-intro' for _,a in self.stack)
    if tag not in ['area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr']:self.stack.append((tag,d))
   def handle_endtag(self,tag):
    if self.stack and self.stack[-1][0]==tag:self.stack.pop()
    else:self.errors.append(tag)
  for r,f in [('/services/career-clarity','service-pages/career-clarity.html'),('/profile-evaluation','tool-pages/profile-evaluation.html')]:
   p=Stack();p.feed(apply((ROOT/f).read_text(encoding='utf8'),r));self.assertFalse(p.errors,r);self.assertFalse(p.stack,r);self.assertFalse(p.form_in_intro)
 def test_gated_content_remains_hidden(self):
  css=(ROOT/'stitch-layouts/layouts.css').read_text();self.assertIn('[hidden]{display:none!important}',css)
if __name__=='__main__':unittest.main()

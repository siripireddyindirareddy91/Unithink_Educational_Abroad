"""Preservation checks for structural page changes, not snapshots of CSS rules."""
from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
import unittest,re
from compositions import apply,Nodes
ROOT=Path(__file__).resolve().parent.parent
class Semantics(HTMLParser):
 def __init__(self,text):
  super().__init__();self.hidden=0;self.words=[];self.fields=[];self.forms=[];self.ids=[];self.feed(text)
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag in ['script','style']:self.hidden+=1
  if tag in ['input','select','textarea']:self.fields.append((tag,d))
  if tag=='form':self.forms.append(d)
  if d.get('id'):self.ids.append(d['id'])
 def handle_endtag(self,tag):
  if tag in ['script','style']:self.hidden-=1
 def handle_data(self,value):
  if not self.hidden and value.strip():self.words.append(value.strip())
class CompositionPreservation(unittest.TestCase):
 def test_existing_content_forms_and_script_order_survive(self):
  for route,file in [('/','homepage/index.html'),('/study-abroad','service-pages/study-abroad.html')]:
   with self.subTest(route=route):
    before=(ROOT/file).read_text(encoding='utf8');after=apply(before,route);a,b=Semantics(before),Semantics(after)
    for text,count in Counter(a.words).items():self.assertGreaterEqual(Counter(b.words)[text],count,text)
    self.assertEqual(a.fields,b.fields);self.assertEqual(a.forms,b.forms)
    self.assertEqual(re.findall(r'<script\b[^>]*>.*?</script>',before,re.S),re.findall(r'<script\b[^>]*>.*?</script>',after,re.S))
    self.assertEqual(apply(after,route),after)
    for id,count in Counter(b.ids).items():self.assertLessEqual(count,max(1,Counter(a.ids)[id]),id)
 def test_home_statistics_and_founder_are_relocated_not_duplicated(self):
  result=apply((ROOT/'homepage/index.html').read_text(encoding='utf8'),'/');nodes=Nodes(result)
  hero=nodes.find(cls='hero-cine');proof=nodes.find(cls='hc-proof');note=nodes.find(cls='home-founder-note');strip=nodes.find(cls='f-strip')
  self.assertTrue(hero['start']<proof['start']<hero['end']);self.assertTrue(note['start']<strip['start']<note['end'])
  self.assertEqual(result.count('class="hc-proof"'),1)
 def test_abroad_explorer_is_separate_and_keeps_its_data(self):
  result=apply((ROOT/'service-pages/study-abroad.html').read_text(encoding='utf8'),'/study-abroad');nodes=Nodes(result)
  hero=nodes.find(cls='split-hero');explorer=nodes.find(id='university-explorer');mapnode=nodes.find(id='ex-abroad')
  self.assertLess(hero['end'],mapnode['start']);self.assertTrue(explorer['start']<mapnode['start']<explorer['end'])
  self.assertIn('application/json',nodes.raw(mapnode));self.assertIn('"pts"',nodes.raw(mapnode))
  for slug in ['germany','uk','australia']:self.assertTrue((ROOT/'public-assets/photos'/f'{slug}-sm.webp').is_file())
if __name__=='__main__':unittest.main()

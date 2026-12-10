"""Dependency-free preservation and structure checks for the homepage enhancement."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin
import re, unittest
ROOT=Path(__file__).resolve().parent.parent
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.ids=[];self.links=[];self.images=[];self.fields=[];self.sections=[];self.body_classes=[];self.feed(text)
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if d.get('id'):self.ids.append(d['id'])
  if tag=='a' and 'href' in d:self.links.append(d['href'])
  if tag=='img':self.images.append(d.get('src'))
  if tag in ('input','select'):self.fields.append((tag,d.get('name'),d.get('required','ABSENT'),d.get('pattern'),d.get('type','text')))
  if tag=='section':self.sections.append(d.get('class'))
  if tag=='body':self.body_classes.append(d.get('class',''))
def canonical(u): return urljoin('https://unithink.in/',u)
class Preservation(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.original=(ROOT/'references/live-homepage.html').read_text(encoding='utf-8');cls.updated=(ROOT/'homepage/index.html').read_text(encoding='utf-8');cls.a=Page(cls.original);cls.b=Page(cls.updated)
 def test_all_existing_sections_preserved(self):
  for section in self.a.sections:self.assertIn(section,self.b.sections)
 def test_all_existing_links_preserved(self):
  self.assertTrue(set(map(canonical,self.a.links))<=set(map(canonical,self.b.links)))
 def test_original_photos_preserved(self):
  self.assertEqual(list(map(canonical,self.a.images)),list(map(canonical,self.b.images)))
 def test_original_form_contract_preserved(self):
  self.assertEqual(self.a.fields,self.b.fields)
  self.assertIn("method='POST'",self.updated);self.assertIn("action='https://unithink.in/thank-you'",self.updated)
  self.assertIn('CallbackForm.astro_astro_type_script_index_0_lang.71SgFAFs.js',self.updated)
 def test_existing_quotes_preserved(self):
  self.assertEqual(re.findall(r'<blockquote[^>]*>.*?</blockquote>',self.original,re.S),re.findall(r'<blockquote[^>]*>.*?</blockquote>',self.updated,re.S))
 def test_stats_prices_languages_preserved(self):
  for text in ['25+','5,500+','712','29','₹3,500 + GST','₹25,000 + GST','₹48,500 + GST']:
   self.assertIn(text,self.updated)
  for code in ['hi','kn','ta','te','ml','mr','bn','gu','pa']:self.assertIn('lang="'+code+'"',self.updated)
 def test_unique_ids_fragments_single_body_class(self):
  self.assertEqual(len(self.b.ids),len(set(self.b.ids)))
  for href in self.b.links:
   if href.startswith('#'):self.assertIn(href[1:],self.b.ids)
  self.assertEqual(len(self.b.body_classes),1);self.assertIn('phase3',self.b.body_classes[0])
  self.assertEqual(len(re.findall(r'\bclass=',re.search(r'<body[^>]*>',self.updated).group())),1)
 def test_seven_tools_and_four_service_cards(self):
  self.assertEqual(self.updated.count('class="ui-card home-tool"'),7)
  self.assertEqual(len(re.findall(r'<a class="path ',self.updated)),4)
 def test_logo_preserved(self):
  svg=lambda s:re.search(r'<a class="logo".*?(<svg.*?</svg>)',s,re.S).group(1)
  self.assertEqual(svg(self.original),svg(self.updated))
 def test_css_tokens_resolve(self):
  css=(ROOT/'homepage/homepage.css').read_text();tokens=(ROOT/'design-system/tokens.css').read_text()
  self.assertTrue(set(re.findall(r'var\((--ui-[\w-]+)',css))<=set(re.findall(r'(--ui-[\w-]+)\s*:',tokens)))
if __name__=='__main__':unittest.main(verbosity=2)

"""Validate a reviewed official NIRF table and optional sourced enrichment. Never infer missing details."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import argparse,datetime,hashlib,html,json,re
ROOT=Path(__file__).resolve().parent
class Table(HTMLParser):
 def __init__(self,text):super().__init__();self.rows=[];self.row=None;self.cell=None;self.feed(text)
 def handle_starttag(self,tag,attrs):
  if tag=='tr':self.row=[]
  if tag in ['td','th']:self.cell=[]
 def handle_data(self,data):
  if self.cell is not None:self.cell.append(data)
 def handle_endtag(self,tag):
  if tag in ['td','th'] and self.cell is not None:
   if self.row is not None:self.row.append(' '.join(''.join(self.cell).split()))
   self.cell=None
  if tag=='tr' and self.row is not None:self.rows.append(self.row);self.row=None
ALLOWED=['nirfindia.org','iitm.ac.in','vit.ac.in','mha.gov.in','education.gov.in','ugc.gov.in','aicte-india.org','admissions.nic.in','jeeadv.ac.in']
def official(url):
 p=urlparse(url);assert p.scheme=='https' and not p.username and not p.password and (p.hostname or '').lower() in ALLOWED or p.scheme=='https' and not p.username and not p.password and any((p.hostname or '').lower().endswith('.'+d) for d in ALLOWED),f'Unreviewed source domain: {url}'
def evidence(s):
 assert isinstance(s,dict) and s.get('title') and s.get('url') and s.get('checked_on');official(s['url']);datetime.date.fromisoformat(s['checked_on']);assert s['checked_on']<=datetime.date.today().isoformat(),'Future verification date'
def validate_record(c,regions):
 assert re.fullmatch(r'[a-z0-9-]{6,80}',c['id']) and c['name'] and c['region_id'] in regions and c['city']
 assert c['ownership'] in ['unknown','government','private'];evidence(c['sources']['identity'])
 for key in ['website','admission_url']:
  if c[key]:official(c[key]);evidence(c['sources'][key])
 if c['ownership']!='unknown':evidence(c['sources']['ownership'])
 for course in c['courses']:
  assert course['name'] and course['level'] in ['UG','PG'] and isinstance(course['specializations'],list);evidence(course['source'])
  for k in ['fee','eligibility']:
   if course.get(k):evidence(course[k]['source'])
  if course.get('fee'):
   f=course['fee'];assert isinstance(f['amount'],(int,float)) and f['amount']>=0 and f['basis'] in ['semester-tuition','annual-tuition','total-tuition'] and re.fullmatch(r'20\d{2}-\d{2}',f['academic_year']) and f['note']
  for exam in course.get('exams',[]):assert exam['name'];evidence(exam['source'])
 for x in c['accreditations']:assert x['agency'] and x['grade'] and isinstance(x['award_year'],int);evidence(x['source'])
 for x in c['placements']:assert isinstance(x['year'],str) and x['scope'] and x['median_annual_inr']>=0 and x['placed']<=x['graduates'];evidence(x['source'])
 r=c.get('ranking')
 if r is not None:
  assert isinstance(r['year'],int) and isinstance(r['rank'],int) and r['rank']>0 and r['category'];evidence(r['source'])
 return c

def import_table(path,year,category,source_url,checked_on,enrichment=None):
 official(source_url);assert 2000<=year<=datetime.date.today().year;datetime.date.fromisoformat(checked_on)
 regions=json.loads((ROOT/'regions.json').read_text(encoding='utf8'));mapping={r['name']:r['id'] for r in regions};mapping.update({'Pondicherry':'puducherry','Jammu & Kashmir':'jammu-and-kashmir','NCT of Delhi':'delhi'})
 rows=Table(Path(path).read_text(encoding='utf-8-sig')).rows;assert rows and rows[0]==['Name','City','State','Rank'],'Require a reviewed Name/City/State/Rank table; never guess columns'
 enriched=enrichment or {};result=[];seen=set();source={'title':f'NIRF {year} official report — {category}','url':source_url,'checked_on':checked_on,'section':'9.10' if category=='Engineering' and year==2025 else None}
 for row in rows[1:]:
  if row==rows[0]:continue
  assert len(row)==4 and row[3].isdigit(),row
  name,city,state,rank=row;assert state in mapping,f'Unmapped region: {state}'
  identity=name+'|'+mapping[state];id='in-'+hashlib.sha256(identity.encode()).hexdigest()[:20];assert id not in seen,'Duplicate institution identity';seen.add(id)
  c={'id':id,'name':name,'city':city,'region_id':mapping[state],'ownership':'unknown','website':None,'admission_url':None,'courses':[],'accreditations':[],'placements':[],'sources':{'identity':source},'checked_on':checked_on,'published':True,'ranking':{'category':category,'year':year,'rank':int(rank),'source':source}}
  extra=enriched.get(name,{})
  for key,value in extra.items():
   assert key in ['ownership','website','admission_url','courses','accreditations','placements','sources'];c[key]=({**c[key],**value} if key=='sources' else value)
  validate_record(c,{r['id'] for r in regions});result.append(c)
 assert result,'No records extracted';return result

def sql_for(records):
 payload=json.dumps(records,ensure_ascii=False,separators=(',',':')).replace("'","''")
 return "select public.import_india_colleges('"+payload+"'::jsonb);\n"
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);p.add_argument('--year',type=int,required=True);p.add_argument('--category',required=True);p.add_argument('--source-url',required=True);p.add_argument('--checked-on',required=True);p.add_argument('--enrichment');p.add_argument('--output',required=True);p.add_argument('--sql-output');a=p.parse_args()
 data=import_table(a.input,a.year,a.category,a.source_url,a.checked_on,json.loads(Path(a.enrichment).read_text(encoding='utf-8-sig')) if a.enrichment else {});Path(a.output).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 if a.sql_output:Path(a.sql_output).write_text(sql_for(data),encoding='utf8')
 print(f'Validated {len(data)} source-backed records; no missing attributes inferred.')

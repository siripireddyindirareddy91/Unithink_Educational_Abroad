"""Validate reviewed detail enrichment and emit a merge-only SQL import. Never infer facts."""
from pathlib import Path
import argparse,json
ROOT=Path(__file__).resolve().parent.parent
ALLOWED={'overview','establishment','address','course_durations','hostel_fees','scholarships','recruiters','infrastructure','faculty','admission_procedure','important_dates','contact','hostel_facilities'}
def validate(value):
 if isinstance(value,dict):
  if any(k in value for k in ['text','year','date','course_name','email','phone']):
   source=value.get('source',{});assert source.get('url','').startswith('https://'),'A sourced fact is required';assert source.get('title');assert len(source.get('checked_on',''))==10
  for k,v in value.items():
   if k!='source':validate(v)
 elif isinstance(value,list):
  for item in value:validate(item)
def sql(file):
 rows=json.loads(file.read_text(encoding='utf-8-sig'));ids={x['id'] for x in json.loads((ROOT/'college-data/colleges.json').read_text(encoding='utf8'))};seen=set()
 for r in rows:
  assert r['college_id'] in ids and r['college_id'] not in seen;seen.add(r['college_id']);assert isinstance(r['details'],dict) and r['details'];assert set(r['details'])<=ALLOWED;validate(r['details'])
 payload=json.dumps(rows,ensure_ascii=False).replace("'","''")
 return "-- Reviewed public facts only. Apply through a privileged migration. Unspecified fields remain intact.\nUPDATE public.india_colleges c SET details=c.details || r.details,updated_at=now() FROM jsonb_to_recordset('"+payload+"'::jsonb) AS r(college_id text,details jsonb) WHERE c.id=r.college_id;\n"
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',type=Path,default=ROOT/'college-data/detail-enrichment.json');p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.write_text(sql(a.input),encoding='utf8');print('Validated detail import written. No database changes executed.')

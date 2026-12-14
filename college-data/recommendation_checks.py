"""Offline curation guard: recommendations never gain identity-based or unsourced rules."""
from pathlib import Path
import datetime,hashlib,json,re
from import_nirf import evidence
ROOT=Path(__file__).resolve().parent
rows=json.loads((ROOT/'recommendation-rules.json').read_text(encoding='utf8'));colleges={c['id']:c for c in json.loads((ROOT/'colleges.json').read_text(encoding='utf8'))}
assert rows and len({(r['college_id'],r['course_name'],r['course_level']) for r in rows})==len(rows)
for row in rows:
 c=colleges[row['college_id']];assert any(x['name']==row['course_name'] and x['level']==row['course_level'] for x in c['courses'])
 rules=row['rules'];evidence(rules['source']);assert isinstance(rules['complete'],bool) and isinstance(rules['current_cycle_verified'],bool)
 if rules['valid_until'] is not None:datetime.date.fromisoformat(rules['valid_until'])
 if rules['current_cycle_verified']:assert rules['valid_until'] and rules['admission_year']
 if rules['complete']:assert not rules.get('pending')
 assert rules['requirements']
 for req in rules['requirements']:
  assert re.fullmatch(r'education\.(tenth|twelfth|undergraduate)\.(qualification|year|percentage|cgpa|cgpaScale)',req['path'])
  assert req['op'] in ['present','min','degree-family','equals'] and req['label']
print('Recommendation curation passed:',len(rows),'sourced policies;',sum(r['rules']['complete'] for r in rows),'complete;',sum(r['rules']['current_cycle_verified'] for r in rows),'current-cycle verified.')
(ROOT.parent/'qa/recommendations-build.json').write_text(json.dumps({'policies':len(rows),'engineVersion':'1.0','maxResults':10,'maxApplicationSelections':10,'policySha256':hashlib.sha256((ROOT/'recommendation-rules.json').read_bytes()).hexdigest()},indent=2)+'\n',encoding='utf8')

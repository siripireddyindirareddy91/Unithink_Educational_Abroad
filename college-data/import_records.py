"""Validate reviewed structured records, including unranked institutions; emit privileged SQL only."""
from pathlib import Path
import argparse,json
from import_nirf import validate_record,sql_for,ROOT
p=argparse.ArgumentParser();p.add_argument('--input',required=True);p.add_argument('--sql-output',required=True);a=p.parse_args()
records=json.loads(Path(a.input).read_text(encoding='utf-8-sig'));assert isinstance(records,list) and 0<len(records)<=500
regions={r['id'] for r in json.loads((ROOT/'regions.json').read_text(encoding='utf8'))};ids=set()
for record in records:
 validate_record(record,regions);assert record['id'] not in ids,'Duplicate record ID';ids.add(record['id'])
Path(a.sql_output).write_text(sql_for(records),encoding='utf8');print(f'Validated {len(records)} reviewed records. Apply generated SQL only through a privileged maintenance connection.')

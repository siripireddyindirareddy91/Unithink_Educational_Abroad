"""Read the owner's workbook; publish only institution names and state labels."""
from pathlib import Path
from collections import Counter
import argparse, hashlib, json, re, unicodedata
from openpyxl import load_workbook

def import_catalog(source):
    book=load_workbook(source,read_only=True,data_only=True)
    sheet=book['College Contacts']
    assert tuple(next(sheet.iter_rows(max_row=1,values_only=True)))==('College Name','State','Email ID','Phone Number')
    records={}; total=0
    for row,values in enumerate(sheet.iter_rows(min_row=2,values_only=True),2):
        name,state=values[:2]
        if not name:continue
        total+=1
        clean=lambda x:re.sub(r'\s+',' ',unicodedata.normalize('NFKC',str(x or ''))).strip()
        name,state=clean(name),clean(state)
        display_state={'Orissa':'Odisha'}.get(state,state or 'Not supplied')
        key=name.casefold()+'|'+display_state.casefold()
        if key not in records:records[key]={'id':hashlib.sha256(key.encode()).hexdigest()[:16],'name':name,'state':display_state,'sourceState':state,'sourceRows':[]}
        records[key]['sourceRows'].append(row)
    book.close()
    colleges=sorted(records.values(),key=lambda x:(x['name'].casefold(),x['state']))
    result={'schemaVersion':1,'source':{'filename':Path(source).name,'sheet':'College Contacts','sha256':hashlib.sha256(Path(source).read_bytes()).hexdigest(),'rowsImported':total,'uniqueColleges':len(colleges),'duplicateRowsConsolidated':total-len(colleges),'publishedColumns':['College Name','State'],'excludedColumns':['Email ID','Phone Number'],'normalizations':{'Orissa':'Odisha'},'limitations':['Courses, fees, cutoffs and eligibility are not supplied.','Jammu is retained as the source location label.']},'states':sorted({c['state'] for c in colleges}),'colleges':colleges}
    assert sum(len(c['sourceRows']) for c in colleges)==total
    Path(__file__).with_name('colleges.json').write_bytes((json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode())
    print('Imported',total,'rows into',len(colleges),'unique college records; personal contact columns excluded.')
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('workbook');import_catalog(parser.parse_args().workbook)

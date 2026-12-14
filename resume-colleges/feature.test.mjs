import {test} from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {deflateRawSync} from 'node:zlib';
import {AREAS,analyzeResume,findColleges,validResumeText,exportCSV} from './matching.mjs';
import {validateFile,docxXML,crc32,MAX_FILE_BYTES} from './read-resume.mjs';
const catalog=JSON.parse(fs.readFileSync(new URL('./colleges.json',import.meta.url)));
test('catalog reconciles all workbook rows without publishing contacts',()=>{
 assert.equal(catalog.colleges.length,1845);assert.equal(catalog.colleges.reduce((n,c)=>n+c.sourceRows.length,0),1847);
 assert.equal(new Set(catalog.colleges.map(c=>c.id)).size,1845);
 assert.equal(new Set(catalog.colleges.flatMap(c=>c.sourceRows)).size,1847);
 for(const c of catalog.colleges){assert.deepEqual(Object.keys(c).sort(),['id','name','sourceRows','sourceState','state']);assert.ok(c.name&&c.state);assert.ok(!c.name.includes('@'));}
 assert.ok(catalog.states.includes('Odisha'));assert.ok(!catalog.states.includes('Orissa'));
});
test('resume signals use background terms without treating a normal Education heading as a teaching qualification',()=>{
 assert.equal(analyzeResume('Education\nB.Tech in Computer Science. Python, Java and software projects.').suggestedArea,'engineering');
 assert.equal(analyzeResume('Education\nI would like to be a student.').suggestedArea,'');
 assert.equal(analyzeResume('MBA finance accounting and marketing').suggestedArea,'business');
});
test('state preference is a hard filter, and every returned subject signal is in the name',()=>{
 const out=findColleges(catalog.colleges,{area:'nursing',state:'Andhra Pradesh',resumeText:'Nursing graduate with clinical nursing placements.'});
 assert.ok(out.length>0);assert.ok(out.every(c=>c.state==='Andhra Pradesh'&&/nursing/i.test(c.name)));
 assert.ok(out.every(c=>c.reasons.length>=2));
});
test('changing study area changes the shortlist; unsupported areas do not generate dummy results',()=>{
 const nursing=findColleges(catalog.colleges,{area:'nursing'}),pharmacy=findColleges(catalog.colleges,{area:'pharmacy'});
 assert.ok(nursing.length&&pharmacy.length);assert.notDeepEqual(nursing.map(c=>c.id),pharmacy.map(c=>c.id));
 assert.equal(findColleges(catalog.colleges,{area:'nursing',state:'Not a supplied location'}).length,0);
 assert.throws(()=>findColleges(catalog.colleges,{area:'imaginary'}),/Choose/);
});
test('general records are opt-in, do not mix conflicting named subjects, and are labelled',()=>{
 const rows=[{id:'a',name:'Sunrise College',state:'A',sourceRows:[2]},{id:'b',name:'Nursing College',state:'A',sourceRows:[3]}];
 assert.equal(findColleges(rows,{area:'engineering'}).length,0);
 const out=findColleges(rows,{area:'engineering',includeGeneral:true});assert.equal(out.length,1);assert.match(out[0].reasons[0],/not verified/);
});
test('browse mode exposes the whole sanitized list, with literal case-insensitive search and no hidden resume influence',()=>{
 assert.equal(findColleges(catalog.colleges,{browse:true}).length,1845);
 const out=findColleges(catalog.colleges,{browse:true,query:'nursing'});assert.ok(out.length);assert.ok(out.every(c=>/nursing/i.test(c.name)));
 assert.equal(findColleges(catalog.colleges,{browse:true,query:'<script>'}).length,0);
});
test('matching does not use identity, protected characteristics or contact details',()=>{
 const a=findColleges(catalog.colleges,{area:'engineering',resumeText:'Python developer, computer science and engineering.'});
 const b=findColleges(catalog.colleges,{area:'engineering',resumeText:'Python developer, computer science and engineering. Name: Different Person. Gender: female. Age 65. Religion X. Email: qa@example.invalid. Phone: 9000000000.'});
 assert.deepEqual(a.map(c=>c.id),b.map(c=>c.id));
});
test('text validation distinguishes empty, short, oversized and useful resumes',()=>{
 assert.equal(validResumeText(''),false);assert.equal(validResumeText('a'.repeat(120001)),false);assert.equal(validResumeText('1234567890'.repeat(6)),false);
 assert.equal(validResumeText('Computer science graduate with Python projects and engineering experience.'),true);
});
test('upload extension, empty file and size limits are enforced',()=>{
 assert.throws(()=>validateFile({name:'resume.pdf',size:0}),/non-empty/);
 assert.throws(()=>validateFile({name:'resume.pdf',size:MAX_FILE_BYTES+1}),/5 MB/);
 assert.throws(()=>validateFile({name:'resume.doc',size:100}),/older DOC/);
 assert.throws(()=>validateFile({name:'resume.exe',size:100}),/PDF/);
 assert.equal(validateFile({name:'RESUME.PDF',size:MAX_FILE_BYTES}),'pdf');
});
function zip(xml,{method=8,crcOffset=0,claimedSize,flags=0}={}){
 const name=Buffer.from('word/document.xml'),raw=Buffer.from(xml),data=method===8?deflateRawSync(raw):raw,crc=(crc32(raw)+crcOffset)>>>0;
 const local=Buffer.alloc(30);local.writeUInt32LE(0x04034b50);local.writeUInt16LE(flags,6);local.writeUInt16LE(method,8);local.writeUInt32LE(crc,14);local.writeUInt32LE(data.length,18);local.writeUInt32LE(raw.length,22);local.writeUInt16LE(name.length,26);
 const central=Buffer.alloc(46);central.writeUInt32LE(0x02014b50);central.writeUInt16LE(flags,8);central.writeUInt16LE(method,10);central.writeUInt32LE(crc,16);central.writeUInt32LE(data.length,20);central.writeUInt32LE(claimedSize??raw.length,24);central.writeUInt16LE(name.length,28);
 const entry=Buffer.concat([local,name,data]),directory=Buffer.concat([central,name]),end=Buffer.alloc(22);end.writeUInt32LE(0x06054b50);end.writeUInt16LE(1,8);end.writeUInt16LE(1,10);end.writeUInt32LE(directory.length,12);end.writeUInt32LE(entry.length,16);
 const file=Buffer.concat([entry,directory,end]);return file.buffer.slice(file.byteOffset,file.byteOffset+file.byteLength);
}
test('DOCX extraction reads stored and compressed document XML with CRC verification',async()=>{
 const xml='<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Engineering resume</w:t></w:r></w:p></w:body></w:document>';
 assert.equal(await docxXML(zip(xml)),xml);assert.equal(await docxXML(zip(xml,{method:0})),xml);
 await assert.rejects(docxXML(zip(xml,{crcOffset:1})),/damaged/);
});
test('DOCX parser rejects encrypted, oversized, entity-based, truncated and wrong-signature content',async()=>{
 for(const buffer of [zip('hi',{flags:1}),zip('hi',{claimedSize:3000000}),zip('<!DOCTYPE x [<!ENTITY a "x">]><x/>'),new ArrayBuffer(22),zip('hi').slice(0,25)])await assert.rejects(docxXML(buffer));
});
test('CSV export includes only college information and neutralizes spreadsheet formulas',()=>{
 const csv=exportCSV([{name:'=IMPORTXML("https://bad.invalid")',state:'Test',reasons:['Keyword match'],sourceRows:[2]}]);
 assert.match(csv,/'=IMPORTXML/);assert.match(csv,/Verification needed/);assert.ok(!csv.includes('resumeText'));
});

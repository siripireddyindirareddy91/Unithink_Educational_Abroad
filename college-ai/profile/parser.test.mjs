import test from 'node:test';import assert from 'node:assert/strict';import {FIELDS,fallbackParse,buildProfile,validateProfile,blankFields} from './parser.mjs';
const resume=`Name: Synthetic Student
Email: student@example.test
Phone: +91 9000000000
Location: Bengaluru
10th
School: Example School
Board: CBSE
Year: 2018
Percentage: 91
12th
School: Example Senior School
Year: 2020
Percentage: 89
Undergraduate
College: Example Engineering College
University: Example University
Degree: B.Tech
Graduation year: 2024
CGPA: 8.5/10
Skills:
Python
SQL
Projects:
Portfolio website
Internships:
Software intern
Certifications:
Cloud fundamentals
Preferred course: Masters in Computer Science
Preferred specialization: Data Science`;
test('extracts explicit academic levels, contact details, experience and preferences without inventing',()=>{const r=fallbackParse(resume);assert.equal(r.fields['personal.fullName'].value,'Synthetic Student');assert.equal(r.fields['education.tenth.year'].value,'2018');assert.equal(r.fields['education.twelfth.percentage'].value,'89');assert.equal(r.fields['education.undergraduate.institution'].value,'Example Engineering College');assert.equal(r.fields['education.undergraduate.cgpa'].value,'8.5');assert.equal(r.fields['education.undergraduate.cgpaScale'].value,'10');for(const key of ['skills','projects','internships','certifications','preferences.course'])assert.ok(r.fields[key].value);assert.equal(r.fields['education.twelfth.university'].status,'missing')});
test('incomplete resumes remain missing; unlabelled names and courses are not invented',()=>{const r=fallbackParse('An ordinary person with software project experience and a passion for learning.');assert.equal(r.fields['personal.fullName'].value,'');assert.equal(r.fields['education.tenth.year'].value,'');assert.equal(r.fields['preferences.course'].status,'missing')});
test('conflicting extraction is flagged and can be corrected before serialization',()=>{const r=fallbackParse(resume+'\nName: Different Name\nEmail: other@example.test');assert.equal(r.fields['personal.fullName'].status,'ambiguous');assert.equal(r.fields['personal.email'].status,'ambiguous');const values=Object.fromEntries(FIELDS.map(([k])=>[k,r.fields[k].value]));values['personal.fullName']='Corrected Student';const p=validateProfile(buildProfile(values));assert.equal(p.personal.fullName,'Corrected Student');assert.deepEqual(p.skills,['Python','SQL']);assert.equal(p.education.undergraduate.cgpa,'8.5')});
test('empty, short, nontext and excessive input is rejected',()=>{for(const input of ['',null,'abc','x'.repeat(120001)])assert.throws(()=>fallbackParse(input))});
test('invalid grades, years, email and blank profile are not saved',()=>{const values=Object.fromEntries(FIELDS.map(([k])=>[k,'']));assert.throws(()=>validateProfile(buildProfile(values)));values['personal.fullName']='Test';for(const [key,value]of [['personal.email','bad email'],['education.tenth.percentage','101'],['education.twelfth.year','20xx'],['education.undergraduate.cgpa','11']]){const v={...values,[key]:value};if(key.endsWith('cgpa'))v['education.undergraduate.cgpaScale']='10';assert.throws(()=>validateProfile(buildProfile(v)));}values['education.undergraduate.cgpa']='8.5';assert.equal(validateProfile(buildProfile(values)).education.undergraduate.cgpaScale,'')});
test('unknown fields and raw resume text are excluded from confirmed schema',()=>{const p=buildProfile({'personal.fullName':'Example'});p.rawResume='private original';p.user_id='other';const valid=validateProfile(p);assert.equal(valid.rawResume,undefined);assert.equal(valid.user_id,undefined);assert.equal(Object.keys(blankFields()).length,FIELDS.length)});

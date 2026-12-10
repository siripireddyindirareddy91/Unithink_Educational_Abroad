const {test}=require('node:test');const assert=require('node:assert/strict');const {matches}=require('./filter.js');
test('matches title or excerpt without case sensitivity',()=>assert.ok(matches('How to write an SOP · Applications','Applications','WRITE sop','')));
test('combines category and search using AND',()=>{assert.ok(matches('University fees','Money','fees','Money'));assert.equal(matches('University fees','Money','fees','Applications'),false);});
test('normalizes accented words without replacing source text',()=>assert.ok(matches('Université and CAFÉ','Choosing','universite cafe','')));
test('empty or whitespace query preserves every item',()=>{assert.ok(matches('Any article','Visas','  ',''));assert.ok(matches('Any article','Visas','','Visas'));});
test('unknown terms yield no match',()=>assert.equal(matches('Study in India','Choosing','zzzz-no-result',''),false));
test('regex metacharacters are literal',()=>{assert.equal(matches('Student guidance','Choosing','.*',''),false);assert.ok(matches('What does C++ mean?','Choosing','C++',''));});
test('markup-like search cannot expand into a match',()=>assert.equal(matches('Student guidance','Choosing','<img onerror=alert(1)>',''),false));

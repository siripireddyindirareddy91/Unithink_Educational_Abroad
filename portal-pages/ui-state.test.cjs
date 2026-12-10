const {test}=require('node:test');
const assert=require('node:assert/strict');
const {state}=require('./ui-state.js');
test('pending UI does not infer login from configuration',()=>assert.equal(state({}),'pending'));
test('provider mounted form is sign-in presentation only',()=>assert.equal(state({signin:true}),'signin'));
test('original visible dashboard drives content presentation',()=>assert.equal(state({dashboard:true}),'content'));
test('original demo flag is always labelled demo',()=>assert.equal(state({demo:true,dashboard:true}),'demo'));
test('access error cannot be hidden by a visible content shell',()=>assert.equal(state({error:true,dashboard:true}),'error'));

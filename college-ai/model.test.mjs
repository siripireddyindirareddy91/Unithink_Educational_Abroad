import test from 'node:test';
import assert from 'node:assert/strict';
import {filterRecords,comparison,directoryPreview} from './model.mjs';
const rows=[{id:'a',name:'Alpha Institute',countryCode:'india',country:'India',region:'Delhi',city:'Delhi',source:'map'},{id:'b',name:'Beta University',countryCode:'uk',country:'United Kingdom',region:'England',city:'London',source:'map'},{id:'c',name:'Gamma College',countryCode:'india',country:'India',region:'Delhi',city:'',source:'spreadsheet'}];
test('filters preserve country, region and source boundaries',()=>{assert.deepEqual(filterRecords(rows,{country:'india',region:'Delhi',source:'spreadsheet'}),[rows[2]]);assert.deepEqual(filterRecords(rows,{query:'  LONDON '}),[rows[1]]);assert.equal(filterRecords(rows,{region:'missing'}).length,0);assert.equal(filterRecords(rows,{query:'<script>'}).length,0);assert.equal(filterRecords(rows).length,3)});
test('comparison handles stale, duplicate and excessive selections',()=>{assert.deepEqual(comparison(rows,['b','b','missing','a']),[rows[1],rows[0]]);assert.deepEqual(comparison(rows,[]),[])});
test('state preview is alphabetical directory data, never an admission ranking',()=>{assert.deepEqual(directoryPreview(rows,'Delhi').map(r=>r.id),['a','c']);assert.deepEqual(directoryPreview(rows,'Unknown'),[]);assert.equal(rows[0].name,'Alpha Institute')});

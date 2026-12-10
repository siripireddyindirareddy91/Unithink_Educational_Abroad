const {test} = require('node:test');
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
class Element {
 constructor() { this.events={}; this.attributes={}; this.classes=new Set(); this.hidden=true; this.open=false; this.focused=false; this.classList={add:x=>this.classes.add(x),remove:x=>this.classes.delete(x),contains:x=>this.classes.has(x),toggle:(x,on)=>on?this.classes.add(x):this.classes.delete(x)}; }
 addEventListener(name,fn) {(this.events[name]??=[]).push(fn);}
 fire(name,e={}) {(this.events[name]??[]).forEach(fn=>fn(e));}
 setAttribute(k,v) {this.attributes[k]=v;}
 getAttribute(k) {return this.attributes[k];}
 focus(){this.focused=true;}
 contains(x){return x===this;}
}
function fixture(active) {
 const toggle=new Element(),nav=new Element(),dropdown=new Element(),summary=new Element(),other=new Element(),form=new Element(),status=new Element();
 toggle.setAttribute('aria-expanded','false'); dropdown.querySelector=()=>summary; other.querySelector=()=>new Element();
 const link=new Element(); link.href='https://unithink.in/services';
 const document=new Element();document.body={dataset:{uiActivePath:active}};document.activeElement=null;
 document.querySelector=s=>({'[data-ui-menu-toggle]':toggle,'[data-ui-nav]':nav,'[data-ui-demo-form]':form}[s]);
 document.querySelectorAll=s=>s==='[data-ui-dropdown]'?[dropdown,other]:s==='[data-ui-nav] a'?[link]:[];
 document.getElementById=()=>status;
 form.reportValidity=()=>true;
 const media=new Element();
 vm.runInNewContext(fs.readFileSync(__dirname+'/components.js','utf8'),{document,window:{matchMedia:()=>media},location:{href:'https://unithink.in/preview'},URL,setTimeout:fn=>fn()});
 return {toggle,nav,dropdown,summary,other,form,status,document,link,media};
}
test('mobile menu exposes expanded state, closes on Escape and restores focus',()=>{
 const f=fixture();assert.equal(f.toggle.hidden,false);assert.ok(f.nav.classes.has('is-enhanced'));
 f.toggle.fire('click');assert.equal(f.toggle.getAttribute('aria-expanded'),'true');assert.ok(f.nav.classes.has('is-open'));
 f.document.fire('keydown',{key:'Escape'});assert.equal(f.toggle.getAttribute('aria-expanded'),'false');assert.ok(f.toggle.focused);
});
test('breakpoint change resets mobile disclosure',()=>{const f=fixture();f.toggle.fire('click');f.media.fire('change');assert.equal(f.toggle.getAttribute('aria-expanded'),'false');});
test('dropdown Escape closes only the dropdown and restores summary focus',()=>{
 const f=fixture();f.dropdown.open=true;let stopped=false;f.dropdown.fire('keydown',{key:'Escape',stopPropagation(){stopped=true;}});
 assert.equal(f.dropdown.open,false);assert.ok(stopped);assert.ok(f.summary.focused);
});
test('opening a dropdown closes its sibling; outside click closes it',()=>{
 const f=fixture();f.dropdown.open=true;f.other.open=true;f.dropdown.fire('toggle');assert.equal(f.other.open,false);
 f.document.fire('click',{target:{}});assert.equal(f.dropdown.open,false);
});
test('active navigation is opt-in and exact-path based',()=>{
 assert.equal(fixture().link.getAttribute('aria-current'),undefined);
 assert.equal(fixture('/services').link.getAttribute('aria-current'),'page');
 assert.equal(fixture('/services/other').link.getAttribute('aria-current'),undefined);
});
test('valid demo form prevents submission and explicitly disclaims data delivery',()=>{
 const f=fixture();let prevented=false;f.form.fire('submit',{preventDefault(){prevented=true;}});
 assert.ok(prevented);assert.equal(f.status.hidden,false);assert.match(f.status.textContent,/Nothing was sent or saved/);assert.ok(f.status.focused);
});
test('invalid demo form never displays completion',()=>{const f=fixture();f.form.reportValidity=()=>false;f.form.fire('submit',{preventDefault(){}});assert.equal(f.status.hidden,true);});

// Offline, dependency-free regression for the Toolkit preview only.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

const html=readFileSync(process.argv[2] ?? new URL('../design-preview/index.html',import.meta.url),'utf8');
const tag=html.match(/<progress\b[^>]*\bid="weekly-progress"[^>]*>/)?.[0];
assert.ok(tag, 'native progress element required');
const attrs=Object.fromEntries([...tag.matchAll(/([\w-]+)="([^"]*)"/g)].map(([,k,v])=>[k,v]));
assert.equal(attrs['aria-labelledby'],'weekly-goal-heading');
assert.equal(attrs['aria-describedby'],'weekly-hours');
assert.ok(html.includes('id="weekly-goal-heading"'));
assert.ok(html.includes('.line[hidden]{display:none}'));
assert.ok(!html.includes('width:68%'));
const script=html.match(/<script>([\s\S]*?)<\/script>/)?.[1];
assert.ok(script);
const inputs={value:attrs.value,max:attrs.max};
const bar={hidden:false,getAttribute:key=>inputs[key]??null};
const percent={}, hours={}, buttons=[], tokens={};
const document={documentElement:{style:{setProperty:(name,value)=>tokens[name]=value}},
  createElement:()=>({setAttribute(k,v){this[k]=v},click(){this.onclick()}}),
  getElementById:id=>({'weekly-progress':bar,'weekly-percent':percent,'weekly-hours':hours,themes:{appendChild:button=>buttons.push(button)}})[id],
  querySelectorAll:()=>buttons,querySelector:()=>buttons[0]};
const context={document,Intl,Number,Math,String};
runInNewContext(script,context,{filename:'preview-inline.js',timeout:1000});
assert.equal(buttons.length,6);
assert.equal(percent.textContent,'75%');
assert.equal(Number(attrs.value)/Number(attrs.max),.75);
for(const button of buttons){
  button.click();
  assert.equal(buttons.filter(b=>b['aria-pressed']==='true').length,1);
  assert.equal(button['aria-pressed'],'true');
  assert.equal(percent.textContent,'75%');
  assert.ok(tokens['--accent']);
}
const cases=[
 ['9','12','75%',false],['6','12','50%',false],
 ['0','12','0%',false],['12','12','100%',false],
 ['15','12','100%',false],['0','0','—',true],
 ['','12','—',true],['-1','12','—',true],
 ['NaN','12','—',true],['9',null,'—',true],
];
for(const [value,max,label,hidden] of cases){
  inputs.value=value;inputs.max=max;
  context.renderWeeklyProgress(bar,percent,hours);
  assert.equal(percent.textContent,label);
  assert.equal(bar.hidden,hidden);
  if(hidden) assert.equal(hours.textContent,'لا يوجد هدف صالح للقياس');
}
console.log('PASS: native progress attributes, six theme toggles and 10 edge cases (DOM stub; not a browser rendering test).');

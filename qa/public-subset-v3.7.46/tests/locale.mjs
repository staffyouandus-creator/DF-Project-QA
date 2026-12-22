/* Actual approved frontend modules in a synthetic DOM model: never load provider or server code. */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import path from 'node:path';
const root=process.argv[2];
const search=fs.readFileSync(path.join(root,'search/assets/js/portal-search-locales-v1.js'),'utf8');
const hub=fs.readFileSync(path.join(root,'hub/assets/js/i18n-v9.1.0.js'),'utf8');
let passed=0, network=0;
const check=(label,fn)=>{fn();console.log('PASS '+label);passed++};
const deny=()=>{network++;throw Error('Network forbidden')};
const languages=['it','en','de','fr','es','nl','pl'];
const dict=Object.fromEntries(languages.map(l=>[l,{title:'Fixture-'+l}]));
const node={textContent:'initial',getAttribute:()=> 'title'};
const unknown={textContent:'unchanged',getAttribute:()=> 'missing'};
const html={lang:'it'};
let change;
const doc={getElementById:()=>({textContent:JSON.stringify(dict)}),documentElement:html,querySelectorAll:()=>[node,unknown]};
const win={};
const run=(code,globals)=>vm.runInNewContext(code,{fetch:deny,XMLHttpRequest:deny,WebSocket:deny,...globals},{timeout:2000});
run(search,{document:doc,window:win,MutationObserver:class{constructor(cb){change=cb} observe(){}}});
for(const lang of languages){html.lang=lang;change();check('search locale '+lang,()=>{assert.equal(node.textContent,'Fixture-'+lang);assert.equal(win.DFSearchLabels().title,'Fixture-'+lang)})}
html.lang='zz';change();check('search fallback',()=>assert.equal(node.textContent,'Fixture-it'));
check('unknown label preserved',()=>assert.equal(unknown.textContent,'unchanged'));
for(const lang of [...languages,'zz-ZZ']){
 const w={DF_I18N_DATA:{nav:{name:'invented'}}}; let event;
 run(hub,{window:w,document:{documentElement:{lang},dispatchEvent:e=>event=e},CustomEvent:class{constructor(type,options){this.type=type;this.detail=options.detail}}});
 await w.dfI18nReady;
 check('hub locale '+lang,()=>{assert.equal(w.DF_I18N.lang,lang==='zz-ZZ'?'it':lang);assert.equal(w.DF_I18N.t('nav.name'),'invented');assert.equal(w.DF_I18N.t('missing','default'),'default');assert.equal(event.type,'df:i18n-ready')});
}
check('network calls zero',()=>assert.equal(network,0));
console.log('Frontend synthetic DOM checks: '+passed);

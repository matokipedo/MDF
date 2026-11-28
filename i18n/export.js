// node i18n/export.js -> refresh i18n/translations.csv from index.html + content.js.
// Adds new phrases, drops removed ones, and KEEPS every existing translation with its status.
// Columns per language: <lang> text, <lang>_status (machine | reviewed | human | glossary | check), <lang>_src (fill bookkeeping).
const fs=require('fs'), vm=require('vm'), path=require('path'); const root=path.join(__dirname,'..'); const F=path.join(__dirname,'translations.csv');
const L=['vmw','yao','nya']; const COLS=['type','key','en','pt',...L.flatMap(l=>[l,l+'_status',l+'_src'])];
function parse(t){ const rows=[]; let row=[], f='', q=false; t=t.replace(/^﻿/,'');
  for(let i=0;i<t.length;i++){ const c=t[i];
    if(q){ if(c==='"'){ if(t[i+1]==='"'){ f+='"'; i++; } else q=false; } else f+=c; }
    else if(c==='"') q=true; else if(c===','){ row.push(f); f=''; } else if(c==='\n'||c==='\r'){ if(c==='\r'&&t[i+1]==='\n') i++; row.push(f); rows.push(row); row=[]; f=''; } else f+=c; }
  if(f||row.length){ row.push(f); rows.push(row); } return rows.filter(r=>r.length>1); }
const old=new Map();
if(fs.existsSync(F)){ const [hd,...rs]=parse(fs.readFileSync(F,'utf8')); for(const r of rs){ const o={}; hd.forEach((h,i)=>o[h]=r[i]||''); old.set(o.type+'|'+o.key,o); } }
const ctx={window:{}}; vm.runInNewContext(fs.readFileSync(root+'/content.js','utf8'),ctx);
const html=fs.readFileSync(root+'/index.html','utf8'); const m=html.match(/const I18N = (\{[\s\S]*?\n\});/);
const I18N=vm.runInNewContext('('+m[1]+')');
const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"'; const out=[COLS.join(',')];
const add=(type,key,en,pt)=>{ const o=old.get(type+'|'+key)||{}; const r={type,key,en,pt}; for(const l of L){ r[l]=o[l]||''; r[l+'_status']=o[l+'_status']||(o[l]?'human':''); r[l+'_src']=o[l+'_src']||''; } out.push(COLS.map(c=>q(r[c])).join(',')); };
for(const [k,v] of Object.entries(I18N)) add('ui',k,v.en,v.pt);
const seen=new Map(); (function walk(o){ if(!o||typeof o!=='object')return; if(typeof o.en==='string'&&!seen.has(o.en)) seen.set(o.en,o.pt); Object.values(o).forEach(walk); })(ctx.window.DFLES_CONTENT);
for(const [en,pt] of seen) add('content',en,en,pt);
fs.writeFileSync(F,'﻿'+out.join('\n')+'\n'); console.log(out.length-1,'phrases');

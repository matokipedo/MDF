// node i18n/export.js  -> i18n/translations.csv (one row per phrase; translators fill vmw / yao / nya)
const fs=require('fs'), vm=require('vm'), path=require('path'); const root=path.join(__dirname,'..');
const ctx={window:{}}; vm.runInNewContext(fs.readFileSync(root+'/content.js','utf8'),ctx);
vm.runInNewContext(fs.readFileSync(root+'/translations.js','utf8'),ctx);
const html=fs.readFileSync(root+'/index.html','utf8'); const m=html.match(/const I18N = (\{[\s\S]*?\n\});/);
const I18N=vm.runInNewContext('('+m[1]+')'); const TR=ctx.window.MDF_TR||{}; const L=['vmw','yao','nya'];
const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"'; const rows=[['type','key','en','pt',...L].join(',')];
for(const [k,v] of Object.entries(I18N)) rows.push(['ui',k,v.en,v.pt,...L.map(l=>((TR[l]||{}).ui||{})[k])].map(q).join(','));
const seen=new Map(); (function walk(o){ if(!o||typeof o!=='object')return; if(typeof o.en==='string'&&!seen.has(o.en)) seen.set(o.en,o.pt); Object.values(o).forEach(walk); })(ctx.window.DFLES_CONTENT);
for(const [en,pt] of seen) rows.push(['content',en,en,pt,...L.map(l=>((TR[l]||{}).content||{})[en])].map(q).join(','));
fs.writeFileSync(__dirname+'/translations.csv','﻿'+rows.join('\n')); console.log(rows.length-1,'phrases');

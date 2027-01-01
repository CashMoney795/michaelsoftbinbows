// Run after build.py. Works out which letter rules suit which list, counts the answers, and writes down new chapters and
// daily dives in server/deep-frozen.json. Chapters and days already written down are never changed, only added to.
//   node tools/deep/finish.js [first day that may be dealt again] [days to write down]
const fs=require('fs'),path=require('path'),S=path.join(__dirname,'../../server/'),db=S+'deep-db.json',fz=S+'deep-frozen.json';
const J=JSON.parse(fs.readFileSync(db)),F=JSON.parse(fs.readFileSync(fz)),load=()=>{for(const f of['deep.js','deep-db.json','deep-frozen.json'])delete require.cache[S+f];return require(S+'deep.js')};
// Nothing the chat filter would stop belongs on a list for teenagers.
const Fl=require('../../server/filter'),bad=w=>{const r=Fl.check(w);return r.text!==w&&r.strike},gone=[],sift=l=>l.split('|').map(x=>{const n=x.split('='),k=n.filter(w=>!bad(w));if(k.length<n.length)gone.push(x);return k.join('=')});
for(const s of Object.values(J.sets)){if(s.l){const l=sift(s.l),c=new Set(s.c),d=[];s.l=l.filter((x,i)=>{if(!x)return false;if(c.has(i))d.push(i-l.slice(0,i).filter(y=>!y).length);return true}).join('|');if(s.c)s.c=d;s.n=s.l.split('|').length}else{for(const k in s.a)s.a[k]=sift(s.a[k]).filter(Boolean).join('|');s.n=Object.values(s.a).reduce((n,l)=>n+(l?l.split('|').length:0),0)}}
console.log('filtered out',gone.length,[...new Set(gone)].slice(0,60).join(', '));
J.rules={};fs.writeFileSync(db,JSON.stringify(J));let D=load();
const LETTER=new Set('animal mammal dog fish insect reptile flower vegetable dessert drink candy sauce occupation sport instrument genre country capital river island mountain language color car superhero videogame fruit cheese tree bird spice fabric dance bread city pokemon boardgame weapon clothing furniture vehicle tool kitchen subject costume dino gem element2 pizza store app clothbrand toy cartoon cartoonchar disneychar villain gamechar fastfood bodypart'.split(' ')),low=s=>s.replace(/[^a-z]/g,'');
const must={};for(const id of F.ids)if(id.includes('.')){const[a,b]=id.split('.');(must[a]=must[a]||new Set).add(b)}
const all=new Set;for(const[id,s]of Object.entries(J.sets)){const list=D.SETS[id].list;for(const x of list)all.add(x.n[0].replace(/ /g,''));const wide=s.l&&s.n>=250&&/^(games|sports|people|music)$/.test(s.t)&&!/^(song|by)/.test(id);if(!LETTER.has(id)&&!s.f&&!wide||s.l&&/, /.test(s.q)&&id!=='proteam')continue;const out=new Set(must[id]);
 for(const[r,R]of Object.entries(D.RULE)){if(s.l&&!/^(b|e|h|dbl|sh)$/.test(r)||r==='two'&&/dog|costume|pokemon|dino|element/.test(id))continue;for(const v of R.v){const l=list.filter(x=>x.n.some(n=>R.f(n,v)));if(s.l){const top=list.slice(0,Math.min(600,list.length*.4)).filter(x=>x.n.some(n=>R.f(n,v)));if(l.length>=40&&top.length>=6&&l.length<list.length*.7)out.add(r+v)}else if(l.length>=24&&l.filter(x=>x.t<3).length>=5&&l.length<=list.length*.8)out.add(r+v)}}
 if(out.size)J.rules[id]=[...out]}
J.total=all.size;fs.writeFileSync(db,JSON.stringify(J).replace(/[^\x00-\x7f]/g,c=>'\\u'+c.charCodeAt(0).toString(16).padStart(4,'0')));
D=load();for(const id of F.ids)if(!D.BY.has(id))throw Error('A prompt went missing: '+id);
// chapters: five prompts each, no list or family twice in one chapter, at most 48 to a theme (progress is one bit each)
for(const t in D.THEMES){const ch=F.ch[t]=F.ch[t]||[],gone=new Set(ch.join(' ').split(' ')),groups=new Map;for(const p of D.P.filter(p=>p.t===t&&!gone.has(p.id)).sort((a,b)=>D.hash(t+a.id)-D.hash(t+b.id))){const g=D.fam(p);(groups.get(g)||groups.set(g,[]).get(g)).push(p)}
 // Fullest groups first, a little shuffled, and no more than three letter rules in a chapter while there is a choice.
 for(;ch.length<48;){const gs=[...groups].filter(([,g])=>g.length).sort((a,b)=>b[1].length*(1+D.hash(ch.length+b[0])%100/50)-a[1].length*(1+D.hash(ch.length+a[0])%100/50)),y=[];for(const go of[0,1,2,2,2,2])for(const[,g]of gs){if(y.length>4||go<2&&y.some(p=>g.took===p))continue;const i=g.findIndex(p=>(go||!p.hard||y.filter(z=>z.hard).length<3)&&!y.some(z=>z.set&&z.set===p.set));if(i<0)continue;g.took=g[i];y.push(...g.splice(i,1))}
  if(y.length<5)break;ch.push(y.sort((a,b)=>!!a.hard-!!b.hard).map(p=>p.id).join(' '))}}
const from=+process.argv[2]||F.days.length+1,to=+process.argv[3]||from+365;F.days.length=Math.min(F.days.length,from-1);fs.writeFileSync(fz,JSON.stringify(F));D=load();D.daily(D.dayOf(to));F.days=D.DAYS.slice(1).map(l=>l.join(' '));
F.ids=D.P.map(p=>p.id);fs.writeFileSync(fz,JSON.stringify(F));
console.log(D.stats(),Object.entries(F.ch).map(([t,c])=>t+' '+c.length).join(', '),'days',F.days.length);

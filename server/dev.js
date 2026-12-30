// Developer tools. Every call here is checked for the admin role in index.js before it arrives.
const CFG0={rate:1,cap:1500,start:150,invite:''};
module.exports=function({missing,war,D,C,user,put,pub,mine,live,log,err,F,ST,mail,TODAY}){
const cfg=()=>{try{return{...CFG0,...JSON.parse(D.setting('cfg','{}'))}}catch{return{...CFG0}}};
const errors=[];const oops=(who,b)=>{const m=String(b.m||'').slice(0,240),w=String(b.w||'').slice(0,120);if(!m)return;const e=errors.find(e=>e.m===m&&e.w===w);if(e){e.n++;e.at=Date.now();e.who=who}else{errors.unshift({m,w,who,n:1,at:Date.now(),ua:String(b.ua||'').slice(0,90)});errors.length=Math.min(errors.length,50)}};
const num=(v,a,b,d)=>{const n=+v;return Number.isFinite(n)?Math.max(a,Math.min(b,n)):d};
const byName=n=>{const r=D.get('SELECT id FROM users WHERE name_key=?',String(n||'').trim().toLowerCase());if(!r)err('No player by that name');return user(r.id)};
const count=(q,...a)=>D.get(q,...a).n;
const ME={ // changes to the admin's own account
 dew:(s,a)=>{s.dew=Math.round(num(a.v,0,1e7,s.dew))},
 unlock:s=>{s.own=C.ITEMS.map(i=>i.id)},
 fresh:s=>{for(const k in s)delete s[k];Object.assign(s,C.fresh(),{dew:cfg().start})},
 stamp:s=>{s.stamps={n:s.stamps.n+1,d:s.stamps.d}},
 today:(s,a,u)=>{s.daily={d:'',n:{},kinds:[],got:[]};s.stamps.d='';s.day={d:'',dew:0};D.run('DELETE FROM puzzles WHERE uid=? AND day=?',u.id,TODAY());D.run('DELETE FROM dives WHERE uid=? AND day=?',u.id,TODAY())},
 factions:(s,a)=>{for(const f of C.FACTIONS)s.flags['f_'+f]=!!a.v;if(!a.v)s.flags.boss=false},
 shuffle:s=>{for(const k of[...C.LOOK,'move','ped','title','name','bubble']){const o=C.ITEMS.filter(i=>i.type===k&&s.own.includes(i.id));s.on[k]=o[Math.random()*o.length|0].id}}};
// The admin has two saves. Dev mode plays on a sandbox save that never reaches a leaderboard; player mode is the real one, with no cheats.
const only=u=>{if(!u.dev)err('Switch to dev mode first. Player mode is cheat-free.')};
const DEV={
 mode(u,a){const on=!!a.on;if(on===!!u.dev)return{me:mine(u)};if(live.busy(u.id))err('Finish your match first');const next=u.alt?C.upgrade(JSON.parse(u.alt)):{...C.fresh(),dew:99999};D.run('UPDATE users SET dev=?,alt=?,state=? WHERE id=?',on?1:0,JSON.stringify(u.state),JSON.stringify(next),u.id);const v=user(u.id);put(v);live.player(pub(v));live.tell(u.id,{t:'me'});return{me:mine(user(u.id))}},
 status(){const size=D.get('PRAGMA page_count').page_count*D.get('PRAGMA page_size').page_size;const n=Date.now();return{cfg:cfg(),errors,misses:missing(),war:war(),stats:{storage:ST.safe?'Permanent':'Temporary',mail:mail.on()?'On':'Not set up',up:Math.round(process.uptime()),memory:Math.round(process.memoryUsage().rss/1048576),db:Math.round(size/1024),online:live.count(),matches:live.matches.size,accounts:count("SELECT COUNT(*) n FROM users WHERE id<>'testbot'"),today:count("SELECT COUNT(*) n FROM users WHERE seen>? AND id<>'testbot'",n-864e5),messages:count('SELECT COUNT(*) n FROM messages'),played:count('SELECT COUNT(*) n FROM matches'),items:C.ITEMS.length,node:process.version}}},
 me(u,a){if(!Object.prototype.hasOwnProperty.call(ME,a.what))err('No such tool');if(a.what!=='fresh')only(u);ME[a.what](u.state,a,u);put(u);live.player(pub(user(u.id)));return{me:mine(user(u.id))}},
 give(u,a){const p=byName(a.name),dew=Math.round(num(a.dew,0,1e6,0)),i=a.item?C.item(a.item):null;if(a.item&&!i)err('No such item');if(!dew&&!i)err('Choose some Dew or an item');if(p.id===u.id)only(u);p.state.dew+=dew;if(i&&!p.state.own.includes(i.id))p.state.own.push(i.id);put(p);log(u.name,`gave ${[dew?dew+' Dew':'',i?i.name:''].filter(Boolean).join(' and ')} to`,p.name);live.player(pub(p));live.tell(p.id,{t:'me'});live.tell(p.id,{t:'note',x:`A gift from ${u.name}: ${[dew?dew+' Dew':'',i?i.name:''].filter(Boolean).join(' and ')}`});return{me:mine(user(u.id))}},
 cfg(u,a){const c=cfg();if('rate'in a)c.rate=num(a.rate,.1,10,1);if('cap'in a)c.cap=Math.round(num(a.cap,0,1e6,1500));if('start'in a)c.start=Math.round(num(a.start,0,1e5,150));if('invite'in a){const v=String(a.invite||'').trim();if(v&&!/^[\w-]{4,24}$/.test(v))err('Use 4 to 24 letters, numbers or dashes for the invite code');c.invite=v}D.setSetting('cfg',JSON.stringify(c));log(u.name,'changed the site settings','',`Dew ×${c.rate}, daily limit ${c.cap}, new accounts get ${c.start}, invite code ${c.invite?'on':'off'}`);live.all({t:'rate',rate:c.rate});return{cfg:c}},
 announce(u,a){const r=F.check(a.text);if(!r.ok)err(r.why||'Write something first');live.all({t:'big',by:pub(u),x:[...r.text].slice(0,80).join('')});return{}},
 clear(u,a){const W={chat(){const ids=D.all('SELECT id FROM messages WHERE hidden=0 AND at>?',Date.now()-864e5*30);D.run('UPDATE messages SET hidden=1 WHERE id NOT IN(SELECT msg FROM reports WHERE open=1 AND msg IS NOT NULL)');live.all({t:'cleared',n:ids.length})},war(){D.run("DELETE FROM settings WHERE k LIKE 'war_%'");live.war()},puzzles(){D.run('DELETE FROM puzzles WHERE day=?',TODAY());D.run('DELETE FROM dives WHERE day=?',TODAY())},misses(){D.run('DELETE FROM misses')},errors(){errors.length=0}};if(!Object.prototype.hasOwnProperty.call(W,a.what))err('No such tool');W[a.what]();log(u.name,'cleared',{chat:'the chat',war:'the faction war',puzzles:"today's puzzle scores",errors:'the error list',misses:'the missing answers list'}[a.what]);return{}},
 restart(u,a){const p=byName(a.name);if(p.role==='admin')err('Use "Start over" for your own account');const f=C.fresh();f.dew=cfg().start;p.state=f;put(p);log(u.name,'reset the progress of',p.name);live.player(pub(p));live.tell(p.id,{t:'me'});return{}}};
return{DEV,cfg,oops}};

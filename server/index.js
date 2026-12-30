// Skylobby server: pages, accounts, the economy, moderation. Live chat and matches are in live.js.
const http=require('http'),fs=require('fs'),path=require('path'),zlib=require('zlib'),crypto=require('crypto');
const A=require('./auth'),F=require('./filter'),mail=require('./mail'),PARK=require('../public/ballpark-data.js'),Dives=require('./dives'),C=require('../public/catalog.js'),openDb=require('./db'),Live=require('./live'),Dev=require('./dev');
const TEST=!!process.env.SKY_TEST,DAY=864e5;
// Accounts must live on a permanent disk. On Railway that means an attached volume, so use it wherever it was mounted,
// and if there is none, say so and refuse new accounts instead of losing them at the next restart.
function storage(env){const want=env.DATA_DIR||path.join(__dirname,'../data'),onRail=!!(env.RAILWAY_ENVIRONMENT_NAME||env.RAILWAY_ENVIRONMENT),vol=env.RAILWAY_VOLUME_MOUNT_PATH;if(!onRail)return{dir:want,safe:true};if(!vol)return{dir:want,safe:false};const a=path.resolve(want),v=path.resolve(vol);return{dir:a===v||a.startsWith(v+path.sep)?a:v,safe:true}}
function create(opt={}){
const ST=opt.dir?{dir:opt.dir,safe:opt.safe!==false}:storage(process.env);
const D=openDb(ST.dir),PROD=process.env.NODE_ENV==='production';
const site=()=>(process.env.PUBLIC_URL||'http://localhost:'+(process.env.PORT||3000)).replace(/\/$/,'');
const err=(m,status=400)=>{throw Object.assign(new Error(m),{status,say:true})};
const lim={// A whole school can share one address, so per-address limits are roomy and per-account limits are tight.
ip:new A.Limit(TEST?1e6:3000,6e4),sign:new A.Limit(TEST?1e6:60,36e5),loginIp:new A.Limit(TEST?1e6:150,9e5),login:new A.Limit(TEST?50:12,9e5),forgotIp:new A.Limit(30,36e5),mail:new A.Limit(5,36e5),op:new A.Limit(TEST?1e6:120,6e4),key:new A.Limit(5,36e5),report:new A.Limit(12,36e5),code:new A.Limit(TEST?1e6:120,6e5),deep:new A.Limit(TEST?1e6:600,6e4),oops:new A.Limit(20,6e5)};

/* ---------- people ---------- */
// The developer's sparring partner: a real row, permanently banned so nobody can ever sign in as it.
if(!D.get("SELECT 1 x FROM users WHERE id='testbot'")){const s=C.fresh();s.on={...s.on,color:'color-chrome',face:'face-visor',hat:'hat-headset'};s.own.push('color-chrome','face-visor','hat-headset');D.run("INSERT OR IGNORE INTO users(id,email,name,name_key,pw,created,banned,state) VALUES('testbot','testbot@invalid','Test_Bot','test_bot','s1$AAAAAAAAAAAAAAAAAAAAAA$AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA',?,?,?)",Date.now(),4e12,JSON.stringify(s))}
const user=id=>{const u=D.get('SELECT * FROM users WHERE id=?',id);if(u){u.state=C.upgrade(JSON.parse(u.state));u.blocks=JSON.parse(u.blocks)}return u};
const put=u=>{for(const i of C.earned(u.state))u.state.own.push(i.id);D.run('UPDATE users SET state=?,blocks=?,pts=? WHERE id=?',JSON.stringify(u.state),JSON.stringify(u.blocks),u.dev?0:C.standing(u.state),u.id)};
const pub=u=>({uid:u.id,name:u.name,look:C.lookOf(u.state.on),title:u.state.on.title,fx:u.state.on.name,bubble:u.state.on.bubble,move:C.item(u.state.on.move).key,ped:C.item(u.state.on.ped).key,pts:C.standing(u.state),wins:C.totalWins(u.state),faction:u.state.faction,role:u.role==='admin'&&!u.dev?'player':u.role,...(u.dev?{dev:true}:{})});
const mine=u=>({uid:u.id,name:u.name,email:u.email,verified:!!u.verified,needsVerify:mail.on()&&!u.verified,role:u.role,dev:!!u.dev,muted:u.muted>Date.now()?u.muted:0,blocks:u.blocks.map(b=>({uid:b,name:D.get('SELECT name FROM users WHERE id=?',b)?.name||'Someone'})),state:u.state});
const canTalk=u=>u.muted>Date.now()?`You are muted until ${new Date(u.muted).toISOString().slice(0,16).replace('T',' ')} UTC.`:mail.on()&&!u.verified?'Confirm your email to chat. The link is in your inbox.':'';
const war=()=>{const w={vowel:0,hard:0,silent:0,typo:0};for(const r of D.all("SELECT k,v FROM settings WHERE k LIKE 'war_%'"))w[r.k.slice(4)]=+r.v;return w};
const addWar=(f,n)=>{if(C.FACTIONS.includes(f)&&n)D.setSetting('war_'+f,(+D.setting('war_'+f,0))+n)};
const byToken=t=>{const s=t&&D.get('SELECT uid,exp FROM sessions WHERE hash=?',A.sha(t));if(!s||s.exp<Date.now())return null;const u=user(s.uid);return u&&u.banned<Date.now()?u:null};
const cookie=req=>/(?:^|; )sid=([\w-]{43})/.exec(req.headers.cookie||'')?.[1];
const setSid=(res,t,age)=>res.setHeader('Set-Cookie',`sid=${t}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${age}${PROD?'; Secure':''}`);
const login=(res,u)=>{const t=A.token();D.run('INSERT INTO sessions VALUES(?,?,?)',A.sha(t),u.id,Date.now()+30*DAY);setSid(res,t,30*86400)};
const link=(u,kind,ms)=>{const t=A.token();D.run('DELETE FROM tokens WHERE uid=? AND kind=?',u.id,kind);D.run('INSERT INTO tokens VALUES(?,?,?,?)',A.sha(t),u.id,kind,Date.now()+ms);return`${site()}/?${kind}=${t}`};
const spend=(t,kind)=>{const k=A.sha(t),r=D.get('SELECT * FROM tokens WHERE hash=? AND kind=?',k,kind);if(!r||r.exp<Date.now())err('That link has expired. Ask for a new one.');D.run('DELETE FROM tokens WHERE hash=?',k);return user(r.uid)};
const sendVerify=u=>mail.send(u.email,'Confirm your Skylobby email',`Hi ${u.name},\n\nTap this link to confirm your email and unlock chat:\n${link(u,'verify',2*DAY)}\n\nIt works once, for two days. If you didn't sign up for Skylobby, ignore this and nothing happens.`);
const goodPw=p=>{if(typeof p!=='string'||p.length<8)err('Use a password of at least 8 characters');if(p.length>200)err('That password is too long');if(/^(password|12345678|qwertyui|skylobby)/i.test(p)||new Set(p).size<4)err('That password is too easy to guess')};
const email=e=>{e=String(e||'').trim().toLowerCase();if(e.length>200||!/^[^\s@<>"]+@[^\s@<>"]+\.[a-z]{2,}$/.test(e))err('That email address does not look right');return e};
// Birthday is used once to work out the age and is never saved.
const age=b=>{const m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(b||'');if(!m)err('Enter your birthday');const n=new Date(),a=n.getUTCFullYear()-m[1]-((n.getUTCMonth()+1)*100+n.getUTCDate()<(+m[2])*100+ +m[3]?1:0);if(a<0||a>120)err('Enter your birthday');return a};

/* ---------- games: the server decides what a result is worth ---------- */
const GAMES={reel:[100,40],spell:[125,20],park:[95,10],plink:[130,20],deep:[105,14],blob:[95,40],bluff:[115,45],chess:[165,20]}; // [most Dew, fewest seconds for a win]
const FLAG={plink:'suns',park:'park',deep:'deep',blob:'blob',bluff:'bluff',chess:'chess'};
const tickets=new Map;setInterval(()=>{const t=Date.now()-6*36e5;for(const[k,v]of tickets)if(v.at<t)tickets.delete(k)},6e5).unref();
const pay=(u,n)=>{const d=new Date().toISOString().slice(0,10),s=u.state;if(s.day.d!==d)s.day={d,dew:0};n=Math.max(0,Math.min(Math.round(n*dev.cfg().rate),dev.cfg().cap-s.day.dew));s.day.dew+=n;s.dew+=n;return n};
const today=()=>new Date().toISOString().slice(0,10);
// Every finished game counts toward the day's goals and stamp. Goals pay by themselves; missing a day never costs anything.
function progress(u,{game,won,dew=0,live,puzzle}){const s=u.state,d=today(),done=[];if(s.daily.d!==d)s.daily={d,n:{},kinds:[],got:[]};const n=s.daily.n,add=(k,v=1)=>n[k]=(n[k]||0)+v;add('play');add('g:'+game);if(won)add('win');if(live)add('live');if(puzzle)add('puzzle');if(dew>0)add('dew',dew);s.daily.kinds=[...new Set([...(s.daily.kinds||[]),game])];n.kinds=s.daily.kinds.length;
 if(s.stamps.d!==d){s.stamps={n:s.stamps.n+1,d};const big=s.stamps.n%7===0,p=big?150:20;s.dew+=p;done.push({text:big?`Stamp ${s.stamps.n}. A full row`:`Daily stamp ${s.stamps.n}`,pay:p})}
 for(const q of C.quests(d))if(!s.daily.got.includes(q.id)&&(n[q.key]||0)>=q.goal){s.daily.got.push(q.id);s.dew+=q.pay;s.flags.quests=(s.flags.quests||0)+1;done.push({text:q.text,pay:q.pay})}return done}
const board=(game,uid)=>{const d=today(),rows=D.all('SELECT p.uid,p.score,u.name FROM puzzles p JOIN users u ON u.id=p.uid WHERE p.day=? AND p.game=? AND u.banned<? ORDER BY p.score DESC,p.at LIMIT 200',d,game,Date.now()),i=rows.findIndex(r=>r.uid===uid);return{top:rows.slice(0,10),rank:i<0?0:i+1,of:rows.length,mine:i<0?null:rows[i].score}};
const OPS={
 // One try each a day. The server marks the answers itself.
 puzzle(u,a){const d=today();if(a.game!=='park')err('No such puzzle');if(!u.dev&&D.get('SELECT 1 x FROM puzzles WHERE day=? AND game=? AND uid=?',d,a.game,u.id))err('You already did this one today');const v=Array.isArray(a.answers)?a.answers:[];let score;
  score=-Math.round(C.daily(d,'park',PARK.Q.length,3).reduce((n,i,k)=>{const g=+v[k];return n+(g>0&&isFinite(g)?Math.min(50,PARK.off(g,PARK.Q[i][2])):50)},0)/3*100);
  if(!u.dev)D.run('INSERT INTO puzzles VALUES(?,?,?,?,?)',d,a.game,u.id,score,Date.now());u.state.dew+=40;return{got:40,score,done:progress(u,{game:a.game,puzzle:true}),board:board(a.game,u.id)}},
 dive(u,a){return dives.dive(u,a)},
 boards(u){return{park:board('park',u.id),deep:board('deep',u.id)}},
 buy(u,a){const i=C.item(a.id),s=u.state;if(!i||i.earn||!(i.price>0))err('That is not for sale');if(s.own.includes(i.id))err('You already own that');if(s.dew<i.price)err('Not enough Dew');s.dew-=i.price;s.own.push(i.id);s.on[i.type]=i.id},
 equip(u,a){const i=C.item(a.id);if(!i||!u.state.own.includes(i.id))err('You do not own that');u.state.on[i.type]=i.id},
 treat(u){if(u.state.dew<C.TREAT)err('Not enough Dew');u.state.dew-=C.TREAT;u.state.given+=30;return()=>live.all({t:'party',by:pub(u)})},
 shout(u,a){const no=canTalk(u);if(no)err(no);if(D.setting('chat')==='closed')err('Chat is closed right now');if(u.state.dew<C.SHOUT)err('Not enough Dew');const r=F.check(a.text);if(!r.ok)err(r.why||'Write something first');const text=[...r.text].slice(0,60).join('');u.state.dew-=C.SHOUT;u.state.given+=10;const m=live.store(u,text);return()=>{live.all({t:'big',by:pub(u),x:text},u.id);live.chat(m)}},
 play(u,a){if(!Object.hasOwn(GAMES,a.game))err('No such game');const s=u.state,mode=String(a.mode||''),key=a.game+'.'+mode;
  // A long run can be left and picked up later, so remember how long was already played.
  for(const[k,v]of tickets)if(v.uid===u.id){tickets.delete(k);const r=v.game+'.'+v.mode;if(Object.hasOwn(C.RUNS,r))s.runs[r]=Math.min(3600,Math.round((Date.now()-v.at)/1000+v.had))}
  const run=Object.hasOwn(C.RUNS,key),had=run&&a.resume?s.runs[key]||0:0;if(run&&!a.resume)delete s.runs[key];const k=A.id();tickets.set(k,{uid:u.id,game:a.game,mode,ch:String(a.ch||''),at:Date.now(),had});return{ticket:k}},
 result(u,a){const k=tickets.get(a.ticket);if(!k||k.uid!==u.id)err('That game is no longer open');tickets.delete(a.ticket);const key=k.game+'.'+k.mode,run=Object.hasOwn(C.RUNS,key)?C.RUNS[key]:null,[max,min]=run?[run[0],run[2]]:GAMES[k.game],low=run?run[1]:40,sec=TEST||u.dev?1e9:(Date.now()-k.at)/1000+k.had,s=u.state,won=!!a.won&&sec>=min;delete s.runs[key];if(sec>=8)C.record(s,a.prog);
  s.plays[k.game]=(s.plays[k.game]||0)+1;let n=Math.round(Math.max(0,Math.min(+a.dew||0,won?max:Math.min(low,Math.max(40,sec/2)))));if(sec<8)n=0;if(won){s.wins[k.game]=(s.wins[k.game]||0)+1;
   if(k.game==='spell'&&k.mode==='pve'){if(C.FACTIONS.includes(k.ch))s.flags['f_'+k.ch]=true;else if(k.ch==='auto'&&C.FACTIONS.every(f=>s.flags['f_'+f]))s.flags.boss=true}
   if(k.game==='spell'&&k.mode==='pvp'&&C.FACTIONS.includes(k.ch)){s.war[k.ch]=(s.war[k.ch]||0)+1;if(!u.dev)addWar(k.ch,1)}
   if(run&&(k.game!=='blob'||k.mode==='tower'&&C.RIVALS.every(r=>s.prog['blob.t'+r])))s.flags['run_'+k.game]=true;
   const f=FLAG[k.game];if(f&&a.flag===f&&(f!=='chess'||['orin','abyssa','moss'].includes(k.ch))&&(f!=='blob'||k.mode==='pvp'))s.flags[f]=true}
  // Which rival was beaten. The page may only name one of the eight, and chess and rival modes must match who was picked.
  if(won&&C.RIVALS.includes(a.foe)&&(!C.RIVALS.includes(k.ch)||k.ch===a.foe))s.rivals[a.foe]=(s.rivals[a.foe]||0)+1;
  if(k.game==='chess'&&k.mode==='mate')s.flags.mates=(s.flags.mates||0)+Math.max(0,Math.min(5,Math.floor(sec/3),a.mates|0));
  const got=pay(u,n);return{got,done:sec>=8?progress(u,{game:k.game,won,dew:got}):[]}},
 faction(u,a){if(!C.FACTIONS.includes(a.id))err('No such faction');u.state.faction=a.id},
 rename(u,a){const n=String(a.name||'').trim(),bad=F.name(n);if(bad)err(bad);if(D.get('SELECT 1 x FROM users WHERE name_key=? AND id<>?',n.toLowerCase(),u.id))err('That name is taken');D.run('UPDATE users SET name=?,name_key=? WHERE id=?',n,n.toLowerCase(),u.id);u.name=n},
 block(u,a){if(a.uid===u.id||!user(a.uid))err('No such player');if(!u.blocks.includes(a.uid)){if(u.blocks.length>=500)err('Your hidden list is full');u.blocks.push(a.uid)}},
 unblock(u,a){u.blocks=u.blocks.filter(b=>b!==a.uid)}};

/* ---------- moderation ---------- */
const RANK={player:0,mod:1,admin:2},log=(m,action,t,note='')=>D.run('INSERT INTO modlog(at,mod,action,target,note) VALUES(?,?,?,?,?)',Date.now(),m,action,t,note);
const above=(m,t)=>{const u=user(t);if(!u)err('No such player');if(RANK[u.role]>=RANK[m.role])err('You can only do that to people below your role',403);return u};
const MOD={
 list(m){return{chat:D.setting('chat','open'),reports:D.all(`SELECT r.msg,r.target,r.text,MIN(r.at) at,COUNT(*) n,GROUP_CONCAT(DISTINCT r.reason) reasons,MIN(r.id) id,u.name,u.muted,u.banned FROM reports r JOIN users u ON u.id=r.target WHERE r.open=1 GROUP BY COALESCE(r.msg,-r.id) ORDER BY n DESC,at LIMIT 100`).map(r=>({...r,context:r.msg?D.all('SELECT m.id,m.text,u.name FROM messages m JOIN users u ON u.id=m.uid WHERE m.id BETWEEN ? AND ? ORDER BY m.id',r.msg-4,r.msg+3):[]})),log:D.all('SELECT at,mod,action,target,note FROM modlog ORDER BY id DESC LIMIT 60'),out:D.all("SELECT id uid,name,role,muted,banned,reason FROM users WHERE id<>'testbot' AND (muted>? OR banned>?) ORDER BY name LIMIT 200",Date.now(),Date.now()),staff:D.all("SELECT id uid,name,role FROM users WHERE role<>'player' ORDER BY role,name")}},
 find(m,a){return{people:D.all('SELECT id uid,name,role,muted,banned,created,pts FROM users WHERE name_key LIKE ? ESCAPE ? ORDER BY name LIMIT 20',String(a.q||'').toLowerCase().replace(/[%_\\]/g,'\\$&')+'%','\\')}},
 dismiss(m,a){const r=D.get('SELECT * FROM reports WHERE id=?',+a.id||0);if(!r)err('No such report');if(r.msg){D.run('UPDATE reports SET open=0 WHERE msg=?',r.msg);D.run('UPDATE messages SET hidden=0 WHERE id=?',r.msg)}else D.run('UPDATE reports SET open=0 WHERE id=?',r.id);log(m.name,'dismissed a report on',user(r.target)?.name||'')},
 remove(m,a){const x=D.get('SELECT * FROM messages WHERE id=?',+a.msg||0);if(!x)err('That message is already gone');above(m,x.uid);D.run('UPDATE messages SET hidden=1 WHERE id=?',x.id);D.run('UPDATE reports SET open=0 WHERE msg=?',x.id);live.all({t:'del',id:x.id});log(m.name,'removed a message by',user(x.uid).name,x.text)},
 mute(m,a){const u=above(m,a.uid),h=Math.max(0,Math.min(+a.hours||0,720));D.run('UPDATE users SET muted=? WHERE id=?',h?Date.now()+h*36e5:0,u.id);log(m.name,h?`muted for ${h} h`:'unmuted',u.name,String(a.note||'').slice(0,200));live.tell(u.id,{t:'note',x:h?`A moderator muted you for ${h} hour${h===1?'':'s'}.`:'You can chat again.'})},
 ban(m,a){const u=above(m,a.uid),d=Math.max(0,Math.min(+a.days||0,36500));if(d>30&&m.role!=='admin')err('Only the admin can ban for more than 30 days',403);const until=d?Date.now()+d*DAY:0;D.run('UPDATE users SET banned=?,reason=? WHERE id=?',until,d?String(a.note||'').slice(0,200):'',u.id);if(d){D.run('DELETE FROM sessions WHERE uid=?',u.id);for(const x of D.all('SELECT id FROM messages WHERE uid=? AND at>? AND hidden=0',u.id,Date.now()-DAY))live.all({t:'del',id:x.id});D.run('UPDATE messages SET hidden=1 WHERE uid=? AND at>?',u.id,Date.now()-DAY);D.run('UPDATE reports SET open=0 WHERE target=?',u.id);live.kick(u.id)}log(m.name,d?`banned for ${d} days`:'unbanned',u.name,String(a.note||'').slice(0,200))},
 chat(m,a){if(m.role!=='admin'&&a.open)err('Only the admin can reopen chat',403);D.setSetting('chat',a.open?'open':'closed');live.all({t:'open',open:!!a.open});log(m.name,a.open?'opened':'closed','chat')},
 role(m,a){if(m.role!=='admin')err('Only the admin can do that',403);const u=above(m,a.uid),r=a.role==='mod'?'mod':'player';D.run('UPDATE users SET role=? WHERE id=?',r,u.id);log(m.name,r==='mod'?'made a moderator of':'removed as moderator',u.name);live.tell(u.id,{t:'me'})}};

/* ---------- account routes ---------- */
const API={
 async signup(b,req,res){if(!ST.safe)err('New accounts are paused while saving is being set up. You can still play as a guest.',503);if(age(b.birthday)<13)err('Sorry, you cannot make an account.',403);const e=email(b.email),n=String(b.name||'').trim(),bad=F.name(n);if(bad)err(bad);goodPw(b.password);const code=dev.cfg().invite;if(code){if(!lim.code.hit(req.ip))err('Too many tries. Wait a few minutes.',429);if(!A.same(String(b.invite||'').trim().toLowerCase(),code.toLowerCase()))err('That invite code is not right')}if(!lim.sign.hit(req.ip))err('Too many new accounts from here. Try again in an hour.',429);
  if(D.get('SELECT 1 x FROM users WHERE name_key=?',n.toLowerCase()))err('That name is taken');if(D.get('SELECT 1 x FROM users WHERE email=?',e))err('That email already has an account. Sign in instead.');const pw=await A.hash(b.password),s=C.fresh(),id=A.id();s.dew=dev.cfg().start;if(['color-sky','color-lime'].includes(b.color))s.on.color=b.color;
  try{D.run('INSERT INTO users(id,email,name,name_key,pw,created,seen,state) VALUES(?,?,?,?,?,?,?,?)',id,e,n,n.toLowerCase(),pw,Date.now(),Date.now(),JSON.stringify(s))}catch{err('That name or email was just taken')}const u=user(id);login(res,u);sendVerify(u);return mine(u)},
 async login(b,req,res){const e=String(b.email||'').trim().toLowerCase().slice(0,200);if(!lim.loginIp.hit(req.ip)||!lim.login.hit('e'+e))err('Too many tries. Wait 15 minutes, or reset your password.',429);const r=D.get('SELECT id,pw,banned,reason FROM users WHERE email=? OR name_key=?',e,e);if(!await A.verify(String(b.password||'').slice(0,200),r?.pw))err('That email and password do not match',401);
  if(r.banned>Date.now())err(`This account is banned until ${new Date(r.banned).toISOString().slice(0,10)}.${r.reason?' Reason: '+r.reason:''}`,403);lim.login.clear('e'+e);login(res,{id:r.id});D.run('UPDATE users SET seen=? WHERE id=?',Date.now(),r.id);return mine(user(r.id))},
 logout(b,req,res){const t=cookie(req);if(t)D.run('DELETE FROM sessions WHERE hash=?',A.sha(t));setSid(res,'',0);if(req.user)live.kick(req.user.id,true,A.sha(t));return{}},
 forgot(b,req){if(PROD&&!mail.on())err('Password emails are not set up yet. Ask the person who runs this site.');if(!lim.forgotIp.hit(req.ip))err('Too many requests. Try again in an hour.',429);const e=String(b.email||'').trim().toLowerCase(),r=D.get('SELECT id FROM users WHERE email=?',e);if(r&&lim.mail.hit('u'+r.id)){const u=user(r.id);mail.send(u.email,'Reset your Skylobby password',`Hi ${u.name},\n\nTap this link to choose a new password:\n${link(u,'reset',36e5)}\n\nIt works once, for one hour. If you didn't ask for this, ignore it and your password stays the same.`)}return{}},
 async reset(b,req,res){goodPw(b.password);if(!lim.loginIp.hit(req.ip))err('Too many tries',429);const h=await A.hash(b.password),u=spend(b.token,'reset');D.run('UPDATE users SET pw=?,verified=1 WHERE id=?',h,u.id);D.run('DELETE FROM sessions WHERE uid=?',u.id);live.kick(u.id,true);if(u.banned>Date.now())err('This account is banned',403);login(res,u);return mine(user(u.id))},
 verify(b){const u=spend(b.token,'verify');D.run('UPDATE users SET verified=1 WHERE id=?',u.id);live.tell(u.id,{t:'me'});return{}},
 me(b,req){return req.user?mine(req.user):{guest:true,invite:!!dev.cfg().invite}},
 // Deep Cuts: opening dives and checking answers. The lists never leave the server until a prompt is over.
 deep:(b,req)=>dives.ask(b,req),
 // Pages report their own crashes here, for the developer tab.
 oops(b,req){if(lim.oops.hit(req.ip))dev.oops(req.user?.name||'Guest',b);return{}}};
const AUTHED={
 resend(b,u){if(u.verified)return{};if(!lim.mail.hit('u'+u.id))err('Too many emails. Try again in an hour.',429);sendVerify(u);return{}},
 async password(b,u,req,res){if(!lim.login.hit('p'+u.id))err('Too many tries. Wait 15 minutes.',429);if(!await A.verify(b.old,u.pw))err('Your current password is not right');goodPw(b.password);D.run('UPDATE users SET pw=? WHERE id=?',await A.hash(b.password),u.id);D.run('DELETE FROM sessions WHERE uid=?',u.id);login(res,u);return{}},
 async 'delete'(b,u,req,res){if(!lim.login.hit('p'+u.id))err('Too many tries. Wait 15 minutes.',429);if(!await A.verify(b.password,u.pw))err('That password is not right');const ids=D.all('SELECT id FROM messages WHERE uid=?',u.id);D.run('DELETE FROM users WHERE id=?',u.id);ids.slice(-100).forEach(x=>live.all({t:'del',id:x.id}));live.kick(u.id);live.all({t:'gone',uid:u.id,forever:true});setSid(res,'',0);return{}},
 admin(b,u){const k=process.env.ADMIN_KEY||'';if(!lim.key.hit(u.id))err('Too many tries. Wait an hour.',429);if(k.length<12||!A.same(b.key,k))err('That key is not right');D.run("UPDATE users SET role='admin' WHERE id=?",u.id);log(u.name,'became admin','');return mine(user(u.id))},
 report(b,u){if(!lim.report.hit(u.id))err('That is a lot of reports. Try again later.',429);const reason=['mean','sexual','personal','spam','threat','other'].includes(b.reason)?b.reason:'other';let m=null,t=b.uid;if(b.msg){m=D.get('SELECT * FROM messages WHERE id=?',+b.msg);if(!m)err('That message is gone');t=m.uid}if(t===u.id||!user(t))err('You cannot report that');
  if(!m&&D.get('SELECT 1 x FROM reports WHERE target=? AND reporter=? AND open=1 AND msg IS NULL',t,u.id))return{};
  try{D.run('INSERT INTO reports(msg,target,reporter,text,reason,at) VALUES(?,?,?,?,?,?)',m?.id??null,t,u.id,m?.text??`(their name or profile: ${user(t).name})`,reason,Date.now())}catch{return{}}
  // Three different people reporting one message hides it until a moderator looks.
  if(m&&RANK[user(t).role]===0&&D.get('SELECT COUNT(*) n FROM reports WHERE msg=?',m.id).n>=3){D.run('UPDATE messages SET hidden=1 WHERE id=?',m.id);live.all({t:'del',id:m.id})}live.staff({t:'reports',n:D.get('SELECT COUNT(*) n FROM reports WHERE open=1').n});return{}}};

/* ---------- http ---------- */
const files=new Map,PUB=path.join(__dirname,'../public'),TYPE={html:'text/html; charset=utf-8',css:'text/css; charset=utf-8',js:'text/javascript; charset=utf-8',svg:'image/svg+xml',png:'image/png',webp:'image/webp',txt:'text/plain; charset=utf-8',webmanifest:'application/manifest+json'};
for(const n of fs.readdirSync(PUB,{recursive:true})){const f=n.split(path.sep).join('/');if(!f.split('/').pop().includes('.'))continue;let b=fs.readFileSync(path.join(PUB,f));if(f.endsWith('.html'))b=Buffer.from(b.toString().replaceAll('{{CONTACT}}',(process.env.CONTACT_EMAIL||'the person who runs this site').replace(/[&<>"]/g,'')));files.set('/'+f,{b,z:/webp|png/.test(f)?b:zlib.gzipSync(b,{level:9}),tag:'"'+crypto.createHash('sha1').update(b).digest('base64url')+'"',type:TYPE[f.split('.').pop()]||'application/octet-stream'})}
const HEAD={'X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer','X-Frame-Options':'SAMEORIGIN','Permissions-Policy':'camera=(), microphone=(), geolocation=()','Content-Security-Policy':"default-src 'none'; script-src 'self'; worker-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; manifest-src 'self'; base-uri 'none'; form-action 'self'; frame-src 'self'; frame-ancestors 'self'"};
const ip=req=>process.env.RAILWAY_ENVIRONMENT_NAME||process.env.RAILWAY_ENVIRONMENT?String(req.headers['x-real-ip']||req.socket.remoteAddress):PROD?(String(req.headers['x-forwarded-for']||'').split(',').pop().trim()||req.socket.remoteAddress):req.socket.remoteAddress;
const sameSite=req=>{const o=req.headers.origin;if(!o)return false;try{return new URL(o).host===req.headers.host}catch{return false}};
const read=req=>new Promise((ok,no)=>{let n=0;const a=[];req.on('data',d=>{n+=d.length;if(n>16384){no(Object.assign(new Error('Too big'),{status:413}));req.destroy()}else a.push(d)});req.on('end',()=>{try{const j=JSON.parse(Buffer.concat(a).toString()||'{}');ok(j&&typeof j==='object'&&!Array.isArray(j)?j:{})}catch{no(Object.assign(new Error('Bad request'),{status:400}))}});req.on('error',no)});
const server=http.createServer(async(req,res)=>{for(const k in HEAD)res.setHeader(k,HEAD[k]);if(PROD)res.setHeader('Strict-Transport-Security','max-age=31536000');const p=req.url.split('?')[0];
 const json=(s,o)=>{const b=JSON.stringify(o);res.writeHead(s,{'Content-Type':'application/json','Cache-Control':'no-store'});res.end(b)};
 try{if(p==='/healthz')return json(200,{ok:true,storage:ST.safe?'permanent':'temporary'});
  if(!p.startsWith('/api/')){if(req.method!=='GET'&&req.method!=='HEAD')return json(405,{error:'Not allowed'});const f=files.get(p==='/'?'/index.html':files.has(p)?p:p+'.html');if(!f){res.writeHead(404,{'Content-Type':'text/plain'});return res.end('Nothing here. Try the lobby.')}
   res.setHeader('ETag',f.tag);res.setHeader('Cache-Control',f.type==='image/webp'?'public, max-age=604800':'no-cache');if(req.headers['if-none-match']===f.tag){res.writeHead(304);return res.end()}const z=/gzip/.test(req.headers['accept-encoding']||'')&&!/png|webp/.test(f.type);res.writeHead(200,{'Content-Type':f.type,Vary:'Accept-Encoding',...(z?{'Content-Encoding':'gzip'}:{}),'Content-Length':(z?f.z:f.b).length});return res.end(req.method==='HEAD'?undefined:z?f.z:f.b)}
  if(req.method!=='POST')return json(405,{error:'Not allowed'});
  // Other websites cannot make a signed-in browser act here: same-origin JSON only.
  if(!sameSite(req)||!/^application\/json/.test(req.headers['content-type']||''))return json(403,{error:'Not allowed'});
  req.ip=ip(req);if(!lim.ip.hit(req.ip))return json(429,{error:'Slow down a little.'});
  const b=await read(req);req.user=byToken(cookie(req));const[,,a,x]=p.split('/'),has=(o,k)=>Object.prototype.hasOwnProperty.call(o,k||'');
  if(!x&&has(API,a))return json(200,await API[a](b,req,res));const u=req.user;if(!u)return json(401,{error:'Sign in first',signedOut:true});if(!lim.op.hit(u.id))return json(429,{error:'Slow down a little.'});
  if(!x&&has(AUTHED,a))return json(200,await AUTHED[a](b,u,req,res));
  if(a==='op'&&has(OPS,x)){let r;try{const own=u.state.own.length;r=D.tx(()=>{const q=OPS[x](u,b);put(u);return q});const extra=typeof r==='function'?(r(),{}):r||{};if(x!=='play'&&x!=='boards'&&(x!=='dive'||extra.got))live.player(pub(u));if(x==='block'||x==='unblock')live.blocks(u.id,u.blocks);if(x==='result'&&u.state.war)live.war();return json(200,{...extra,earned:x==='result'?u.state.own.slice(own):[],me:mine(u)})}catch(e){if(e.say)return json(e.status,{error:e.message,me:mine(user(u.id))});throw e}}
  if(a==='mod'&&has(MOD,x)){if(!RANK[u.role])return json(403,{error:'Not allowed'});return json(200,MOD[x](u,b)||{})}
  if(a==='dev'&&has(dev.DEV,x)){if(u.role!=='admin')return json(403,{error:'Not allowed'});return json(200,D.tx(()=>dev.DEV[x](u,b))||{})}
  json(404,{error:'No such thing'})}
 catch(e){if(!e.status)console.error(e);if(!res.headersSent)json(e.status||500,{error:e.status?e.message:'Something broke on our side. Try again.'})}});
server.headersTimeout=15000;server.requestTimeout=20000;
const dives=Dives({D,C,TEST,err,today,progress,board,user,limit:lim.deep});
const live=Live({rate:()=>dev.cfg().rate,server,D,C,F,user,put,pub,mine,canTalk,byToken,cookie,sameSite,war,addWar,pay,progress,PARK,dives,log,TEST,sha:A.sha});
const dev=Dev({missing:()=>dives.missing(),war,D,C,user,put,pub,mine,live,log,err,F,ST,mail,TODAY:today});
D.tidy();const tt=setInterval(()=>{try{D.tidy()}catch(e){console.error('tidy',e)}},6*36e5);tt.unref();
return{server,D,live,safe:ST.safe,stop:()=>new Promise(r=>{clearInterval(tt);live.stop();server.close(()=>{D.close();r()});server.closeAllConnections?.()})}}
module.exports=create;create.storage=storage;
if(require.main===module){const port=+process.env.PORT||3000,s=create();s.server.listen(port,'0.0.0.0',()=>{console.log(`Skylobby is up on port ${port}`);if(!s.safe)console.error('NO PERMANENT STORAGE. Attach a volume to this service in Railway with the mount path /data. New accounts are paused until then.');if(!mail.on())console.warn('No RESEND_API_KEY: password reset emails are off, and chat opens without a confirmed email.');if((process.env.ADMIN_KEY||'').length<12)console.warn('Set ADMIN_KEY (12+ characters) so you can become the admin.')});for(const k of['SIGTERM','SIGINT'])process.on(k,()=>s.stop().then(()=>process.exit(0)))}

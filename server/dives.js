// Deep Cuts on the server: opening dives, checking answers, and the daily dive, which is timed and marked here.
const DB=require('./deep'),F=require('./filter');
module.exports=({D,C,TEST,err,today,progress,board,user,limit})=>{
const SECS=25,LEAD=TEST?0:2,GRACE=2.5,OF=7,clock=()=>Date.now();
const now7=()=>DB.daily(today()),isToday=id=>now7().includes(id);
const out=ids=>ids.map(id=>({id,q:DB.q(id)}));
// Answers nobody has put on a list yet, counted so the owner can see what is missing. No names are kept.
function miss(p,text){const s=DB.strip(text).slice(0,40);if(s.length<3||!/[a-z]{3}/.test(s))return;const f=F.check(s);if(!f.ok||f.text!==s)return;const r=D.run('UPDATE misses SET n=n+1 WHERE p=? AND a=?',p,s);if(!r.changes&&D.get('SELECT COUNT(*) n FROM misses').n<4000)D.run('INSERT INTO misses VALUES(?,?,1)',p,s)}
const some=id=>{const b=DB.get(id),l=b.list.map((x,i)=>i).filter(i=>b.list[i].t===4),h=l.filter(i=>b.list[i].h),q=h.length>5?h:l;return[...q].sort(()=>Math.random()-.5).slice(0,4).map(i=>DB.show(b,i).name)};
const reveal=(id,r)=>({...r,pearl:DB.pearl(id),more:some(id)});
function judge(p,a){const r=DB.find(p,a);if(r.i!=null)return reveal(p,{ok:true,...DB.show(DB.get(p),r.i)});if(!r.near&&!r.why)miss(p,String(a));return r}
// A rival's answer. Skill decides how deep they reach and how often they freeze.
function bot(p,skill){if(Math.random()>.74+skill*.24)return null;const b=DB.get(p),x=Math.random()*.55+skill*.55,t=x<.2?0:x<.3?1:x<.55?2:x<.86?3:4,l=b.list.map((y,i)=>i).filter(i=>b.list[i].t===t&&(t<4||b.list[i].h)),q=l.length?l:b.list.map((y,i)=>i).filter(i=>b.list[i].t===2);return DB.show(b,q[Math.random()*q.length|0])}
const done=(u,d=today())=>!!D.get('SELECT 1 x FROM puzzles WHERE day=? AND game=? AND uid=?',d,'deep',u.id);
// ---- open to everyone, signed in or not
const ASK={
 home(b,u){const n=DB.dayNo(today());return{day:n,stats:DB.stats(),themes:Object.entries(DB.THEMES).map(([id,name])=>({id,name,n:DB.CH[id].length})),done:u?done(u):false}},
 open(b){const no=new Set(now7()),n=b.n|0;let ids;if(b.how==='free'&&n>=1&&n<=1e6)ids=DB.deal('free'+n,no);else if(b.how==='past'&&n>=1&&n<DB.dayNo(today()))ids=DB.daily(DB.dayOf(n));
  else if(b.how==='theme'){ids=DB.chapter(String(b.t),n);if(!ids)err('No such chapter');ids=ids.map(id=>no.has(id)?DB.P.find(p=>p.t===b.t&&!no.has(p.id)&&!ids.includes(p.id)).id:id)}
  else if(b.how==='rival')ids=DB.deal('r'+Math.random(),no);else if(b.how==='pass')ids=DB.deal('p'+Math.random(),no,18);else err('No such dive');
  const sk=Math.max(0,Math.min(1,+b.skill||0));return{qs:out(ids),...(b.how==='rival'?{foe:ids.map(id=>bot(id,sk))}:{}),...(b.how==='pass'?{bots:ids.map(id=>Array.from({length:26},(_,i)=>bot(id,(i%13)/12)).filter(Boolean))}:{})}},
 say(b){const p=String(b.p);if(!DB.BY.has(p))err('No such prompt');if(isToday(p))err('That prompt is in today\'s daily dive, so it is locked until tomorrow.');return judge(p,b.a)},
 hint(b){const p=String(b.p);if(!DB.BY.has(p)||isToday(p))err('No hint for that one');const l=some(p)[0]||DB.pearl(p);return{hint:[...l].map((c,k)=>k===0||c===' '?c:'_').join('')}},
 gone(b){const p=String(b.p);if(!DB.BY.has(p)||isToday(p))err('Not yet');return reveal(p,{ok:false})},
 sheet(b,u){const p=String(b.p);if(!DB.BY.has(p))err('No such prompt');if(isToday(p)&&!(u&&(done(u)||u.dev&&!load(u))))err('Finish today\'s dive first');return DB.sheet(p)}};
// ---- the daily dive: one try, the clock runs here, and leaving does not stop it
// Answers are kept by name, so a longer list never changes what somebody said.
const name=(id,i)=>DB.get(id).list[i].n[0],read=r=>JSON.parse(r.ans).map((a,k)=>{if(a==null)return null;const n=typeof a==='number'?DB.was(r.day,k,a):a;return n==null?null:DB.at(now7()[k],n)}),write=ans=>JSON.stringify(ans.map((i,k)=>i==null?null:name(now7()[k],i)));
const sand=new Map; // the developer's practice dive never touches the real one
const load=u=>{if(u.dev){const s=sand.get(u.id);return s&&s.day===today()?s:null}const r=D.get('SELECT * FROM dives WHERE day=? AND uid=?',today(),u.id);return r&&{...r,ans:read(r)}},keep=(u,s)=>u.dev?sand.set(u.id,{...s,day:today()}):D.run('INSERT INTO dives VALUES(?,?,?,?) ON CONFLICT(day,uid) DO UPDATE SET at=excluded.at,ans=excluded.ans',today(),u.id,s.at,write(s.ans));
const over=(u,ans)=>{const ids=now7(),all=D.all('SELECT day,uid,ans FROM dives WHERE day=?',today()).filter(r=>r.uid!==u.id).map(read);return{over:true,day:DB.dayNo(today()),rows:ids.map((id,k)=>{const b=DB.get(id),i=ans[k]??null;return{id,q:b.q,pearl:DB.pearl(id),same:i==null?0:all.filter(a=>a[k]===i).length,...(i==null?{}:DB.show(b,i))}}),board:board('deep',u.id)}};
function dive(u,a){const ids=now7();let s=load(u);if(!u.dev&&done(u))return over(u,s?.ans||[]);
 if(a.do==='go'&&(!s||u.dev&&s.ans.length>=OF))s={ans:[],at:clock()+LEAD*1000};if(!s)err('That dive is closed. Open it again.');
 // at is when the prompt on screen started. 0 means it is answered and the next one has not been opened.
 if(s.at&&clock()>s.at+(SECS+GRACE)*1000){s.ans.push(null);s.at=0}
 let r={};const n=s.ans.length-(s.at?0:1);
 if(a.do==='say'&&s.at){r=judge(ids[n],a.a);if(r.ok){s.ans.push(DB.find(ids[n],a.a).i);s.at=0}}
 else if(a.do==='next'&&!s.at&&s.ans.length<OF)s.at=clock()+LEAD*1000;
 keep(u,s);const pts=s.ans.reduce((t,i,k)=>t+(i==null?0:DB.PTS[DB.get(ids[k]).list[i].t]),0);
 if(a.do==='next'&&!s.at&&s.ans.length>=OF){let got=0,dn=[];if(!u.dev)D.run('INSERT OR IGNORE INTO puzzles VALUES(?,?,?,?,?)',today(),'deep',u.id,pts*10,clock());got=40;u.state.dew+=40;const p=u.state.prog;p['deep.day']=Math.max(p['deep.day']||0,pts*10);p['deep.days']=(p['deep.days']||0)+1;if(pts>=500)u.state.flags.deep=true;dn=progress(u,{game:'deep',puzzle:true});return{...over(u,s.ans),got,done:dn,score:pts*10}}
 const k=s.at?s.ans.length:s.ans.length-1,last=s.ans[k];return{n:k,of:OF,q:DB.q(ids[k]),m:pts*10,day:DB.dayNo(today()),...(s.at?{ms:s.at+SECS*1000-clock(),...r}:r.ok?r:reveal(ids[k],last==null?{ok:false,late:true}:{ok:true,...DB.show(DB.get(ids[k]),last)})),live:!!s.at}}
return{ask(b,req){if(!limit.hit(req.user?req.user.id:'ip'+req.ip))err('Slow down a little.',429);const k=String(b.k||'');if(!Object.hasOwn(ASK,k))err('No such thing');return ASK[k](b,req.user)},dive,bot,judge,isToday,now7,missing:()=>D.all('SELECT p,a,n FROM misses ORDER BY n DESC,a LIMIT 150').map(r=>({...r,q:DB.q(r.p)||r.p}))}};

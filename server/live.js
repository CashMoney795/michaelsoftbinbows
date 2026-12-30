// Live side: who is here, chat, matchmaking, and the referee for live matches.
const {WebSocketServer}=require('ws'),fs=require('fs'),path=require('path'),vm=require('vm');
const {Chess}=require('../public/chess-rules.js');
const W={};vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../public/words.js'),'utf8'),W.ctx={Set});const ANSWERS=[...W.ctx.ANSWERS],GUESSES=new Set(W.ctx.GUESSES);
const mark=(g,w)=>{const r=Array(5).fill('x'),l=[...w];for(let i=0;i<5;i++)if(g[i]===w[i]){r[i]='g';l[i]=0}for(let i=0;i<5;i++)if(r[i]==='x'){const k=l.indexOf(g[i]);if(k>=0){r[i]='y';l[k]=0}}return r.join('')};
const DEEP=require('./deep'),{Pass}=require('../public/deep-pass.js');
const pick=a=>a[Math.random()*a.length|0];
module.exports=function({rate,server,D,C,F,user,put,pub,mine,canTalk,byToken,cookie,sameSite,war,addWar,pay,progress,PARK,dives,log,TEST,sha}){
const wss=new WebSocketServer({noServer:true,maxPayload:4096}),conns=new Map; // uid -> Set of sockets
const send=(s,o)=>{if(s.readyState===1&&s.bufferedAmount<1e6)s.send(JSON.stringify(o))};
const each=f=>{for(const[,set]of conns)for(const s of set)f(s)};
const all=(o,not)=>{const x=JSON.stringify(o);each(s=>{if(s.uid!==not&&s.readyState===1&&s.bufferedAmount<1e6)s.send(x)})};
const tell=(uid,o)=>conns.get(uid)?.forEach(s=>send(s,o));
const staff=o=>each(s=>{if(s.role!=='player')send(s,o)});
const msgOut=(m,u)=>({id:m.id,x:m.text,at:m.at,by:pub(u)});
const history=()=>D.all('SELECT * FROM(SELECT * FROM messages WHERE hidden=0 ORDER BY id DESC LIMIT 40) ORDER BY id').map(m=>msgOut(m,user(m.uid)));
const store=(u,text)=>{const at=Date.now(),r=D.run('INSERT INTO messages(uid,text,at) VALUES(?,?,?)',u.id,text,at);return msgOut({id:Number(r.lastInsertRowid),text,at},u)};
const chat=m=>each(s=>{if(!s.blocks.includes(m.by.uid))send(s,{t:'chat',m})});
let warT=0;const warOut=()=>{clearTimeout(warT);warT=setTimeout(()=>all({t:'war',war:war()}),300)};

/* ---------- matches ---------- */
const queues={chess:[],spell:[],blob:[],park:[],deep:[]},GRACE=TEST?1200:20000;
class Match{constructor(game,a,b){this.game=game;this.s=[a,b];this.uid=[a.uid,b.uid];this.id=Math.random().toString(36).slice(2);this.done=false;this.gone=[0,0];this.at=Date.now();[a,b].forEach((x,i)=>{x.match=this;x.seat=i;unwatch(x)});matches.add(this);this.eyes=new Set;lives()}
 // What people watching may see. Never includes anything that could help a player.
 show(now){if(!this.eyes.size)return;const go=()=>{this.shT=0;for(const e of this.eyes)send(e,{t:'view',id:this.id,v:this.view()})};if(now){clearTimeout(this.shT);return go()}this.shT||=setTimeout(go,350)}
 hello(i){const o=user(this.uid[1-i]);return{t:'match',id:this.id,game:this.game,seat:i,opp:o?pub(o):{name:'Someone'},data:this.data(i)}}
 begin(){[0,1].forEach(i=>send(this.s[i],this.hello(i)))}
 to(i,o){if(this.s[i])send(this.s[i],{t:'m',id:this.id,...o})}
 left(i){if(this.done)return;this.s[i]=null;this.to(1-i,{k:'away',ms:GRACE});clearTimeout(this.gone[i]);this.gone[i]=setTimeout(()=>this.end(1-i,'left'),GRACE)}
 back(i,sock){clearTimeout(this.gone[i]);this.s[i]=sock;sock.match=this;sock.seat=i;send(sock,{...this.hello(i),again:true});this.to(1-i,{k:'back'})}
 end(w,why){if(this.done)return;this.done=true;matches.delete(this);clearInterval(this.brain);this.stop?.();this.show(true);for(const e of this.eyes){send(e,{t:'watchend',id:this.id,winner:w<0?'':user(this.uid[w])?.name||''});e.eye=null}lives();this.gone.forEach(clearTimeout);const day=Date.now()-864e5,n=D.get('SELECT COUNT(*) n FROM matches WHERE at>? AND ((a=? AND b=?) OR (a=? AND b=?))',day,this.uid[0],this.uid[1],this.uid[1],this.uid[0]).n;
  const sand=this.uid.some(x=>user(x)?.dev); // someone is on a sandbox save
  if(!this.dev&&!sand)D.run('INSERT INTO matches(game,a,b,winner,at) VALUES(?,?,?,?,?)',this.game,this.uid[0],this.uid[1],w<0?'':this.uid[w],Date.now());
  // Full pay needs a real game: not over in seconds, and not the same two people over and over.
  const real=TEST||this.dev||Date.now()-this.at>15000,rate=this.dev?1:n>=8?0:n>=4?.5:1;
  [0,1].forEach(i=>{const u=user(this.uid[i]);if(!u||u.id==='testbot')return;const won=w===i,s=u.state,had=s.own.length;let got=0,done=[];D.tx(()=>{s.plays[this.game]=(s.plays[this.game]||0)+1;if(real)got=pay(u,Math.round((won?110:w<0?50:why==='left'?0:30)*rate));if(real)done=progress(u,{game:this.game,won,dew:got,live:true});if(won&&real&&rate){s.wins[this.game]=(s.wins[this.game]||0)+1;s.flags.livewins=(s.flags.livewins||0)+1;if(this.game==='chess'||this.game==='blob')s.flags[this.game]=true;if(this.game==='spell'){const f=this.fac[i];s.war[f]=(s.war[f]||0)+5;if(!this.dev&&!sand){addWar(f,5);warOut()}}}put(u)});
   if(this.s[i]){this.s[i].match=null;send(this.s[i],{t:'over',id:this.id,won,draw:w<0,why,got,rate,done,earned:s.own.slice(had),line:this.line?.(i)||'',me:mine(user(u.id))})}all({t:'player',p:pub(u)})})}}
const matches=new Set;
class ChessM extends Match{constructor(a,b){Math.random()<.5?super('chess',a,b):super('chess',b,a);this.g=new Chess;this.clock=[6e5,6e5];this.turnAt=Date.now();this.arm()}
 data(){return{moves:this.g.history(),clock:this.now()}}
 now(){const c=[...this.clock];c[this.g.turn()==='w'?0:1]-=Date.now()-this.turnAt;return c}
 arm(){clearTimeout(this.tm);const i=this.g.turn()==='w'?0:1;this.tm=setTimeout(()=>this.end(1-i,'time'),this.clock[i])}
 view(){return{moves:this.g.history(),clock:this.now()}}
 stop(){clearTimeout(this.tm)}
 msg(i,m){if(m.k==='resign')return this.end(1-i,'resign');if(m.k!=='mv'||(this.g.turn()==='w'?0:1)!==i)return;const ok=/^[a-h][1-8]$/;if(!ok.test(m.from)||!ok.test(m.to))return;const c=this.now();if(!this.g.move({from:m.from,to:m.to,promotion:'q'}))return this.to(i,{k:'st',...this.data()});this.clock=c;this.turnAt=Date.now();this.arm();[0,1].forEach(j=>this.to(j,{k:'st',...this.data()}));if(this.g.in_checkmate())this.end(i,'mate');else if(this.g.in_draw()||this.g.in_stalemate()||this.g.in_threefold_repetition()||this.g.insufficient_material())this.end(-1,'draw')}}
const ROUND=TEST?60000:150000;
class SpellM extends Match{constructor(a,b){super('spell',a,b);this.fac=[a.want,b.want];this.score=[0,0];this.used=new Set;this.deal()}
 deal(){do this.word=pick(ANSWERS);while(this.used.has(this.word));this.used.add(this.word);this.rows=[[],[]];this.best=[0,0];this.pause=false;this.ends=Date.now()+ROUND;clearTimeout(this.tm);this.tm=setTimeout(()=>this.over(-1),ROUND);const no=[...'etaoinsrhldcum'].filter(c=>!this.word.includes(c)).sort(()=>Math.random()-.5).slice(0,2);this.tip=this.fac.map(f=>f==='vowel'?{vowels:[...this.word].filter(c=>'aeiou'.includes(c)).length}:f==='typo'?{out:no}:{})}
 data(i){return{fac:[this.fac[i],this.fac[1-i]],score:[this.score[i],this.score[1-i]],rows:this.rows[i],theirs:this.rows[1-i].map(r=>r.m),tip:this.tip[i],ms:this.ends-Date.now()}}
 view(){return{rows:this.rows.map(r=>r.map(x=>x.m)),score:this.score,fac:this.fac}}
 stop(){clearTimeout(this.tm)}
 line(i){return`Final score ${this.score[i]} to ${this.score[1-i]}.`}
 over(w){if(this.done||this.pause)return;this.pause=true;clearTimeout(this.tm);if(w>=0)this.score[w]++;[0,1].forEach(i=>this.to(i,{k:'round',word:this.word,won:w<0?null:w===i,score:[this.score[i],this.score[1-i]]}));this.tm=setTimeout(()=>{if(w>=0&&this.score[w]===2)return this.end(w,'words');if(this.used.size>=9)return this.end(this.score[0]===this.score[1]?-1:this.score[0]>this.score[1]?0:1,'words');this.deal();[0,1].forEach(i=>this.to(i,{k:'deal',...this.data(i)}))},TEST?100:2600)}
 msg(i,m){if(m.k==='resign')return this.end(1-i,'resign');if(m.k!=='guess'||this.pause||this.rows[i].length>5)return;const g=String(m.w||'').toLowerCase();if(!/^[a-z]{5}$/.test(g)||!GUESSES.has(g))return this.to(i,{k:'no',w:g.slice(0,5)});const r=mark(g,this.word),n=[...r].filter(c=>c==='g').length,fresh=n>this.best[i];this.best[i]=Math.max(n,this.best[i]);this.rows[i].push({w:g,m:r});this.to(i,{k:'row',w:g,m:r});this.to(1-i,{k:'their',m:r});if(g===this.word)return this.over(i);if(fresh&&this.fac[1-i]!=='silent'&&this.rows[1-i].length){this.to(1-i,{k:'ink',ms:this.fac[i]==='hard'?9000:4500});this.to(i,{k:'inked'})}if(this.rows[0].length>5&&this.rows[1].length>5)this.over(-1)}}
class BlobM extends Match{constructor(a,b){super('blob',a,b);this.seed=Math.random()*2**31|0;this.pts=[0,0];this.sent=[0,0];this.tm=setTimeout(()=>this.end(this.pts[0]===this.pts[1]?-1:this.pts[0]>this.pts[1]?0:1,'time'),6e5)}
 data(){return{seed:this.seed}}
 view(){return{b:this.last||['',''],pts:this.pts}}
 stop(){clearTimeout(this.tm)}
 msg(i,m){if(m.k==='resign')return this.end(1-i,'resign');if(m.k==='dead')return this.end(1-i,'buried');
  if(m.k==='g'){const n=Math.max(0,Math.min(m.n|0,72)),most=30+(Date.now()-this.at)/1000*6;this.sent[i]+=n;if(n&&this.sent[i]<=most)this.to(1-i,{k:'g',n})} // more junk than anyone could earn is ignored
  if(m.k==='b'&&typeof m.b==='string'&&/^[0-5]{84}$/.test(m.b)){this.pts[i]=Math.max(this.pts[i],Math.min(m.s|0,(Date.now()-this.at)/1000*900));(this.last||=['',''])[i]=m.b;this.to(1-i,{k:'b',b:m.b,s:this.pts[i]})}}}
// Ballpark and Deep Cuts: both players answer the same question in secret, then both answers are shown.
class QuizM extends Match{constructor(game,a,b){super(game,a,b);if(game==='park'){const s=new Set;while(s.size<3)s.add(Math.random()*PARK.Q.length|0);this.qs=[...s]}else this.qs=DEEP.deal('live'+Math.random(),new Set(dives.now7()),5);this.n=-1;this.tot=[0,0];this.next()}
 get secs(){return this.game==='park'?50:25}
 get q(){return this.game==='park'?this.qs[this.n]:DEEP.q(this.qs[this.n])}
 data(){return{q:this.q,n:this.n,of:this.qs.length,tot:this.tot,ms:this.ends-Date.now(),in:this.a.map(x=>x!=null)}}
 view(){return{q:this.q,n:this.n,of:this.qs.length,tot:this.tot,in:this.a.map(x=>x!=null),rev:this.rev}}
 stop(){clearTimeout(this.tm)}
 next(){this.n++;this.a=[null,null];this.rev=null;this.ends=Date.now()+this.secs*1000;clearTimeout(this.tm);this.tm=setTimeout(()=>this.reveal(),this.secs*1000);if(this.n)[0,1].forEach(i=>this.to(i,{k:'ask',...this.data(i)}))}
 reveal(){if(this.done||this.rev)return;clearTimeout(this.tm);const pk=this.game==='park',it=pk?PARK.Q[this.qs[this.n]]:DEEP.get(this.qs[this.n]),s=this.a.map(v=>pk?(v==null?50:Math.min(50,PARK.off(v,it[2]))):(v==null?0:DEEP.show(it,v).pts*10));s.forEach((v,i)=>this.tot[i]+=v);this.rev={v:pk?this.a:this.a.map(v=>v==null?null:DEEP.show(it,v).name),s,...(pk?{}:{pearl:DEEP.pearl(this.qs[this.n])})};
  [0,1].forEach(i=>this.to(i,{k:'rev',you:{v:this.rev.v[i],s:s[i]},them:{v:this.rev.v[1-i],s:s[1-i]},tot:[this.tot[i],this.tot[1-i]],pearl:this.rev.pearl}));this.show(true);
  this.tm=setTimeout(()=>{if(this.n+1<this.qs.length){this.next();return this.show(true)}const[a,b]=this.tot;this.end(Math.abs(a-b)<.005?-1:(pk?a<b:a>b)?0:1,'words')},TEST?120:6000)}
 line(i){const f=v=>this.game==='park'?`${(v/this.qs.length).toFixed(2)}×`:`${v.toLocaleString('en-US')} m`;return this.rev?`You ${f(this.tot[i])}, them ${f(this.tot[1-i])}.`:''}
 msg(i,m){if(m.k==='resign')return this.end(1-i,'resign');if(m.k!=='a'||this.a[i]!=null||this.rev)return;if(this.game==='park'){const v=+m.v;if(!(v>0)||!isFinite(v))return;this.a[i]=v}else{const r=dives.judge(this.qs[this.n],String(m.v||'').slice(0,80));if(!r.ok)return this.to(i,{k:'no',near:r.near,why:r.why});this.a[i]=DEEP.find(this.qs[this.n],String(m.v).slice(0,80)).i}this.to(i,{k:'ok'});this.to(1-i,{k:'theyin'});if(this.a.every(x=>x!=null))this.reveal()}}
class ParkM extends QuizM{constructor(a,b){super('park',a,b)}}class DeepM extends QuizM{constructor(a,b){super('deep',a,b)}}
const KIND={chess:ChessM,spell:SpellM,blob:BlobM,park:ParkM,deep:DeepM};
// Matches anyone can watch from the plaza.
const liveList=()=>[...matches].slice(-12).map(m=>({id:m.id,game:m.game,who:m.uid.map(u=>{const x=user(u);return x?{uid:u,name:x.name}:{uid:u,name:'Someone'}}),eyes:m.eyes.size}));
let lvT=0;function lives(){clearTimeout(lvT);lvT=setTimeout(()=>all({t:'lives',list:liveList()}),200)}
function unwatch(s){if(s.eye){s.eye.eyes.delete(s);s.eye=null;lives()}}
function watch(s,id){unwatch(s);const m=[...matches].find(m=>m.id===id);if(!m)return send(s,{t:'watchend',id,winner:'',late:true});if(s.match)return;m.eyes.add(s);s.eye=m;lives();send(s,{t:'watching',id,game:m.game,who:m.uid.map(u=>{const x=user(u);return x?pub(x):{name:'Someone'}}),v:m.view()})}
// Challenges: one person asks another, and nothing starts until they say yes.
const invites=new Map;
function invite(s,uid,game,want){const no=x=>send(s,{t:'noinvite',x}),n=Date.now();if(!KIND[game]||s.match||uid===s.uid)return;roomLeave(s);if(n-(s.asked||0)<(TEST?0:4000))return no('Give them a second before asking again.');s.asked=n;const t=[...(conns.get(uid)||[])].filter(o=>!o.blocks.includes(s.uid)&&!s.blocks.includes(o.uid));if(!t.length)return no('They are not around right now.');if(t.some(o=>o.match))return no('They are in a match right now.');
 leaveQ(s);dropInvites(s);if(game==='spell')s.want=C.FACTIONS.includes(want)?want:'vowel';const id=Math.random().toString(36).slice(2),v={from:s,uid,game,tm:setTimeout(()=>{invites.delete(id);no('No answer. Maybe next time.');tell(uid,{t:'uninvite',id})},45000)};invites.set(id,v);tell(uid,{t:'invite',id,game,by:pub(user(s.uid))});send(s,{t:'asked'})}
const dropInvites=s=>{for(const[id,v]of invites)if(v.from===s){clearTimeout(v.tm);invites.delete(id);tell(v.uid,{t:'uninvite',id})}};
function answer(s,id,yes,want){const v=invites.get(id);if(!v||v.uid!==s.uid)return send(s,{t:'noinvite',x:'That challenge has ended.'});clearTimeout(v.tm);invites.delete(id);tell(s.uid,{t:'uninvite',id});if(!yes)return send(v.from,{t:'noinvite',x:'They passed this time.'});if(v.from.readyState!==1||v.from.match||s.match)return send(s,{t:'noinvite',x:'They are already in a match.'});leaveQ(s);if(v.game==='spell')s.want=C.FACTIONS.includes(want)?want:'hard';const m=new KIND[v.game](v.from,s);if(v.from.play){v.from.match=m;v.from.seat=m.s.indexOf(v.from);v.from.play()}m.begin()}
const leaveQ=s=>{for(const k in queues){const i=queues[k].indexOf(s);if(i>=0)queues[k].splice(i,1)}s.q=null};
function queue(s,game,want){if(!queues[game]||s.match)return;roomLeave(s);leaveQ(s);if(game==='spell'){s.want=C.FACTIONS.includes(want)?want:'vowel'}const q=queues[game],i=q.findIndex(o=>o.uid!==s.uid&&!o.blocks.includes(s.uid)&&!s.blocks.includes(o.uid)&&o.readyState===1);if(i<0){q.push(s);s.q=game;send(s,{t:'waiting',game,online:conns.size});return}const o=q.splice(i,1)[0];o.q=null;new KIND[game](o,s).begin()}

/* ---------- the test bot: lets the developer try live games alone ---------- */
function testbot(game){const b={uid:'testbot',role:'player',readyState:1,bufferedAmount:0,blocks:[],want:pick(C.FACTIONS),send(){}};
 b.play=()=>{const m=b.match,i=b.seat,go=o=>{if(!m.done){m.msg(i,o);if(!m.done)m.show()}};let t=0,busy=0,grid=Array(84).fill('0');m.dev=true;
  m.brain=setInterval(()=>{if(m.done)return clearInterval(m.brain);t++;
   if(game==='chess'){if((m.g.turn()==='w'?0:1)===i&&++busy>1){busy=0;const l=m.g.moves({verbose:true}),c=l.filter(x=>x.captured),v=pick(c.length&&Math.random()<.7?c:l);if(v)go({k:'mv',from:v.from,to:v.to})}}
   else if(game==='spell'){if(t%9===0)go({k:'guess',w:pick(ANSWERS)})}
   else if(game==='blob'){if(t%3===0){const x=Math.random()*6|0;for(let y=13;y>5;y--)if(grid[y*6+x]==='0'){grid[y*6+x]=String(1+Math.random()*4|0);break}if(grid.filter(c=>c!=='0').length>40)grid.fill('0');go({k:'b',b:grid.join(''),s:t*20})}if(t%22===0)go({k:'g',n:2+Math.random()*5|0})}
   else if(m.a&&m.a[i]==null&&!m.rev&&++busy>4){busy=0;if(game==='park')go({k:'a',v:+(PARK.Q[m.qs[m.n]][2]*10**((Math.random()-.5)*1.4)).toPrecision(2)||1});else{const r=dives.bot(m.qs[m.n],.6);if(r)go({k:'a',v:r.name})}}},TEST?40:700)};return b}
/* ---------- Pass the urchin: two to eight people in a room with a four letter code ---------- */
const rooms=new Map,CODE='BCDFGHJKLMNPQRSTVWXZ',SEATS=8,Q=TEST?.02:1;
const roomOut=r=>({t:'room',code:r.code,open:r.open,host:r.who[0]?.uid,who:r.who.map(s=>{const u=user(s.uid);return u?pub(u):{uid:s.uid,name:'Someone'}}),g:r.g?.view()||null});
const roomTell=(r,o)=>new Set([...r.who,...(r.seats||[])]).forEach(s=>s.room===r&&send(s,o));
const roomAll=r=>roomTell(r,roomOut(r));
const openRooms=()=>[...rooms.values()].filter(r=>r.open&&!r.g&&r.who.length<SEATS).slice(0,8).map(r=>({code:r.code,n:r.who.length,by:user(r.who[0].uid)?.name||'Someone'}));
function roomLeave(s){const r=s.room;if(!r)return;s.room=null;const i=r.who.indexOf(s);if(i>=0)r.who.splice(i,1);if(r.g){const k=r.seats.indexOf(s);if(k>=0)r.g.drop(k)}if(!r.who.length){r.g?.stop();rooms.delete(r.code);return}roomAll(r)}
function roomPlay(r){r.seats=[...r.who];r.t0=Date.now();const names=r.seats.map(s=>user(s.uid)?.name||'Someone'),qs=DEEP.deal('room'+Math.random(),new Set(dives.now7()),21).map(id=>({id,q:DEEP.q(id)}));
 r.g=new Pass(names,qs,{quick:Q,on:v=>{roomTell(r,{t:'urchin',v,seats:r.seats.map(s=>s.uid),names});if(v.phase==='over'){const seats=r.seats,ms=Date.now()-r.t0,real=TEST||ms>45000;r.g=null;
  seats.forEach((s,i)=>{if(r.who.includes(s)===false)return;const u=user(s.uid);if(!u)return;const won=i===v.win;let got=0,done=[];D.tx(()=>{u.state.plays.deep=(u.state.plays.deep||0)+1;if(real){got=pay(u,won?40+seats.length*10:25);done=progress(u,{game:'deep',won,dew:got,live:true});if(won)u.state.wins.deep=(u.state.wins.deep||0)+1}put(u)});send(s,{t:'urchinend',won,got,done,names,win:v.win,me:mine(user(u.id))});all({t:'player',p:pub(user(u.id))})})}}});
 roomAll(r);r.g.start()}
function room(s,m){const no=x=>send(s,{t:'roomno',x}),r=s.room,k=m.do;
 if(k==='list')return send(s,{t:'rooms',list:openRooms()});if(k==='leave')return roomLeave(s);
 if(k==='make'||k==='join'){if(s.match)return no('Finish your match first.');roomLeave(s);leaveQ(s);let q;if(k==='make'){if(rooms.size>200)return no('Too many rooms are open. Try again soon.');let c;do c=Array.from({length:4},()=>pick([...CODE])).join('');while(rooms.has(c));q={code:c,open:!!m.open,who:[],g:null};rooms.set(c,q)}
  else{q=rooms.get(String(m.code||'').toUpperCase().replace(/[^A-Z]/g,'').slice(0,4));if(!q)return no('No room with that code.');if(q.g)return no('They are in the middle of a game. Try again in a minute.');if(q.who.length>=SEATS||q.who.some(o=>o.uid===s.uid||o.blocks.includes(s.uid)||s.blocks.includes(o.uid)))return no('You cannot join that room.')}
  q.who.push(s);s.room=q;return roomAll(q)}
 if(!r)return no('That room has closed.');
 if(k==='start'){if(r.who[0]!==s||r.g)return;if(r.who.length<2)return no('You need at least two people.');return roomPlay(r)}
 if(k==='say'&&r.g){const i=r.seats.indexOf(s);if(i<0||r.g.phase!=='play'||r.g.turn!==i)return;const a=dives.judge(r.g.qs[r.g.k].id,String(m.a||'').slice(0,80));if(!a.ok)return send(s,{t:'urchinno',near:a.near,x:a.near?'':a.why||'Not on the list. Try another.'});const w=r.g.say(i,a);if(w)send(s,{t:'urchinno',x:w+'.'})}}
const isDev=s=>{const u=user(s.uid);return u?.role==='admin'&&!!u.dev};
function devMatch(s,game,want){if(!isDev(s)||!KIND[game]||s.match)return;leaveQ(s);dropInvites(s);s.want=C.FACTIONS.includes(want)?want:'vowel';const b=testbot(game),m=new KIND[game](s,b);b.match=m;b.seat=m.s.indexOf(b);b.play();m.begin()}
function devInvite(s,game){if(!isDev(s)||!KIND[game])return;const b=testbot(game),id=Math.random().toString(36).slice(2);invites.set(id,{from:b,uid:s.uid,game,tm:setTimeout(()=>{invites.delete(id);tell(s.uid,{t:'uninvite',id})},45000)});tell(s.uid,{t:'invite',id,game,by:pub(user('testbot'))})}

/* ---------- chat ---------- */
const strikes=new Map;
function talk(s,x){const u=user(s.uid);if(!u)return;const no=canTalk(u);if(no)return send(s,{t:'note',x:no});if(D.setting('chat')==='closed'&&u.role==='player')return send(s,{t:'note',x:'Chat is closed right now.'});const n=Date.now();s.said=(s.said||[]).filter(t=>n-t<20000);if(!TEST&&(n-(s.said.at(-1)||0)<1200||s.said.length>=8))return send(s,{t:'note',x:'Slow down a second.'});const r=F.check(x);
 if(!r.ok){if(r.why)send(s,{t:'note',x:r.why});if(r.strike){const k=(strikes.get(u.id)||[]).filter(t=>n-t<6e5);k.push(n);strikes.set(u.id,k);if(k.length>=3&&u.role==='player'){strikes.delete(u.id);D.run('UPDATE users SET muted=? WHERE id=?',n+36e5,u.id);log('Auto filter','muted for 1 h',u.name,'Three refused messages in ten minutes');send(s,{t:'note',x:'You are muted for an hour because of repeated rule-breaking messages.'})}}return}
 if(r.text===s.lastText&&n-(s.said.at(-1)||0)<30000)return send(s,{t:'note',x:'You just said that.'});s.lastText=r.text;s.said.push(n);if(r.priv)send(s,{t:'note',x:'Links and personal details are taken out to keep everyone safe.'});chat(store(u,r.text))}

/* ---------- sockets ---------- */
const top=()=>D.all('SELECT id FROM users WHERE banned<? AND dev=0 ORDER BY pts DESC LIMIT 30',Date.now()).map(r=>pub(user(r.id)));
server.on('upgrade',(req,sock,head)=>{const no=c=>{sock.write(`HTTP/1.1 ${c}\r\nConnection: close\r\n\r\n`);sock.destroy()};if(req.url!=='/live'||!sameSite(req))return no('403 Forbidden');const t=cookie(req),u=byToken(t);if(!u)return no('401 Unauthorized');if((conns.get(u.id)?.size||0)>=4)return no('429 Too Many Requests');wss.handleUpgrade(req,sock,head,s=>{s.sess=sha(t);join(s,u)})});
function join(s,u){s.uid=u.id;s.role=u.role;s.blocks=u.blocks;s.alive=true;const first=!conns.has(u.id);if(first)conns.set(u.id,new Set);conns.get(u.id).add(s);D.run('UPDATE users SET seen=? WHERE id=?',Date.now(),u.id);
 const people=new Map(top().map(p=>[p.uid,p]));for(const id of conns.keys()){const x=user(id);if(x)people.set(id,pub(x))}
 send(s,{t:'hello',players:[...people.values()],online:[...conns.keys()],chat:history(),open:D.setting('chat')!=='closed',war:war(),lives:liveList(),rate:rate(),reports:u.role==='player'?0:D.get('SELECT COUNT(*) n FROM reports WHERE open=1').n});
 if(first)each(o=>o!==s&&send(o,{t:'in',p:pub(u)}));
 let bucket=60,last=Date.now();
 s.on('pong',()=>s.alive=true);s.on('error',()=>{});
 s.on('message',raw=>{const n=Date.now();bucket=Math.min(60,bucket+(n-last)/1000*20);last=n;if(--bucket<0)return s.close(1008,'too fast');let m;try{m=JSON.parse(raw)}catch{return}if(!m||typeof m!=='object')return;
  try{if(m.t==='chat')talk(s,m.x);else if(m.t==='queue')queue(s,m.game,m.want);else if(m.t==='unqueue'){leaveQ(s);dropInvites(s)}else if(m.t==='room')room(s,m);else if(m.t==='invite')invite(s,String(m.uid),m.game,m.want);else if(m.t==='answer')answer(s,String(m.id),!!m.yes,m.want);else if(m.t==='devmatch')devMatch(s,m.game,m.want);else if(m.t==='devinvite')devInvite(s,m.game);else if(m.t==='devend'){if(s.match?.dev)s.match.end(m.won===null?-1:m.won?s.seat:1-s.seat,'words')}else if(m.t==='watch')watch(s,String(m.id));else if(m.t==='unwatch')unwatch(s);
   else if(m.t==='emote'){const k='emote-'+String(m.k).slice(0,20);if(n-(s.emo||0)<900)return;if(C.item(k)?.type==='emote'&&user(s.uid)?.state.own.includes(k)&&(s.emo=n))each(o=>{if(!o.blocks.includes(s.uid))send(o,{t:'emote',uid:s.uid,k:k.slice(6)})})}
   else if(m.t==='m'&&s.match&&s.match.id===m.id){const g=s.match;g.msg(s.seat,m);if(!g.done)g.show()}
   else if(m.t==='resume'){const g=[...matches].find(g=>g.id===m.id),i=g?g.uid.indexOf(s.uid):-1;if(i>=0&&!g.s[i])g.back(i,s);else if(!g)send(s,{t:'lost',id:m.id})}}catch(e){console.error('live',e)}});
 s.on('close',()=>{roomLeave(s);leaveQ(s);dropInvites(s);unwatch(s);if(s.match)s.match.left(s.seat);const set=conns.get(s.uid);set?.delete(s);if(set&&!set.size){conns.delete(s.uid);all({t:'out',uid:s.uid})}})}
const beat=setInterval(()=>each(s=>{if(!s.alive)return s.terminate();s.alive=false;s.ping()}),25000);beat.unref();
return{busy:uid=>[...conns.get(uid)||[]].some(s=>s.match),count:()=>conns.size,all,tell,staff,store,chat,player:p=>all({t:'player',p}),war:warOut,blocks:(uid,b)=>conns.get(uid)?.forEach(s=>s.blocks=b),
 kick(uid,quiet,sess){conns.get(uid)?.forEach(s=>{if(sess&&s.sess!==sess)return;if(!quiet)send(s,{t:'kicked'});s.close(4001,'signed out')})},matches,
 stop(){clearInterval(beat);clearTimeout(warT);clearTimeout(lvT);for(const r of rooms.values()){r.g?.stop();for(const x of r.who)x.room=null}rooms.clear();for(const v of invites.values())clearTimeout(v.tm);for(const m of matches){m.done=true;m.stop?.();m.gone.forEach(clearTimeout);clearTimeout(m.shT)}each(s=>s.terminate());wss.close()}}};

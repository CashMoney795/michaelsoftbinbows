// Live side: who is here, chat, matchmaking, and the referee for live matches.
const {WebSocketServer}=require('ws'),fs=require('fs'),path=require('path'),vm=require('vm');
const {Chess}=require('../public/chess-rules.js');
const W={};vm.runInNewContext(fs.readFileSync(path.join(__dirname,'../public/words.js'),'utf8'),W.ctx={Set});const ANSWERS=[...W.ctx.ANSWERS],GUESSES=new Set(W.ctx.GUESSES);
const mark=(g,w)=>{const r=Array(5).fill('x'),l=[...w];for(let i=0;i<5;i++)if(g[i]===w[i]){r[i]='g';l[i]=0}for(let i=0;i<5;i++)if(r[i]==='x'){const k=l.indexOf(g[i]);if(k>=0){r[i]='y';l[k]=0}}return r.join('')};
const pick=a=>a[Math.random()*a.length|0];
module.exports=function({server,D,C,F,user,put,pub,mine,canTalk,byToken,cookie,sameSite,war,addWar,pay,log,TEST,sha}){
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
const queues={chess:[],spell:[],blob:[]},GRACE=TEST?1200:20000;
class Match{constructor(game,a,b){this.game=game;this.s=[a,b];this.uid=[a.uid,b.uid];this.id=Math.random().toString(36).slice(2);this.done=false;this.gone=[0,0];this.at=Date.now();[a,b].forEach((x,i)=>{x.match=this;x.seat=i});matches.add(this)}
 hello(i){const o=user(this.uid[1-i]);return{t:'match',id:this.id,game:this.game,seat:i,opp:o?pub(o):{name:'Someone'},data:this.data(i)}}
 begin(){[0,1].forEach(i=>send(this.s[i],this.hello(i)))}
 to(i,o){if(this.s[i])send(this.s[i],{t:'m',id:this.id,...o})}
 left(i){if(this.done)return;this.s[i]=null;this.to(1-i,{k:'away',ms:GRACE});clearTimeout(this.gone[i]);this.gone[i]=setTimeout(()=>this.end(1-i,'left'),GRACE)}
 back(i,sock){clearTimeout(this.gone[i]);this.s[i]=sock;sock.match=this;sock.seat=i;send(sock,{...this.hello(i),again:true});this.to(1-i,{k:'back'})}
 end(w,why){if(this.done)return;this.done=true;matches.delete(this);this.stop?.();this.gone.forEach(clearTimeout);const day=Date.now()-864e5,n=D.get('SELECT COUNT(*) n FROM matches WHERE at>? AND ((a=? AND b=?) OR (a=? AND b=?))',day,this.uid[0],this.uid[1],this.uid[1],this.uid[0]).n;
  D.run('INSERT INTO matches(game,a,b,winner,at) VALUES(?,?,?,?,?)',this.game,this.uid[0],this.uid[1],w<0?'':this.uid[w],Date.now());
  // Full pay needs a real game: not over in seconds, and not the same two people over and over.
  const real=TEST||Date.now()-this.at>15000,rate=n>=8?0:n>=4?.5:1;
  [0,1].forEach(i=>{const u=user(this.uid[i]);if(!u)return;const won=w===i,s=u.state,had=s.own.length;let got=0;D.tx(()=>{s.plays[this.game]=(s.plays[this.game]||0)+1;if(real)got=pay(u,Math.round((won?110:w<0?50:why==='left'?0:30)*rate));if(won&&real&&rate){s.wins[this.game]=(s.wins[this.game]||0)+1;s.flags.livewins=(s.flags.livewins||0)+1;if(this.game!=='spell')s.flags[this.game]=true;if(this.game==='spell'){const f=this.fac[i];s.war[f]=(s.war[f]||0)+5;addWar(f,5);warOut()}}put(u)});
   if(this.s[i]){this.s[i].match=null;send(this.s[i],{t:'over',id:this.id,won,draw:w<0,why,got,rate,earned:s.own.slice(had),line:this.line?.(i)||'',me:mine(user(u.id))})}all({t:'player',p:pub(u)})})}}
const matches=new Set;
class ChessM extends Match{constructor(a,b){Math.random()<.5?super('chess',a,b):super('chess',b,a);this.g=new Chess;this.clock=[6e5,6e5];this.turnAt=Date.now();this.arm()}
 data(){return{moves:this.g.history(),clock:this.now()}}
 now(){const c=[...this.clock];c[this.g.turn()==='w'?0:1]-=Date.now()-this.turnAt;return c}
 arm(){clearTimeout(this.tm);const i=this.g.turn()==='w'?0:1;this.tm=setTimeout(()=>this.end(1-i,'time'),this.clock[i])}
 stop(){clearTimeout(this.tm)}
 msg(i,m){if(m.k==='resign')return this.end(1-i,'resign');if(m.k!=='mv'||(this.g.turn()==='w'?0:1)!==i)return;const ok=/^[a-h][1-8]$/;if(!ok.test(m.from)||!ok.test(m.to))return;const c=this.now();if(!this.g.move({from:m.from,to:m.to,promotion:'q'}))return this.to(i,{k:'st',...this.data()});this.clock=c;this.turnAt=Date.now();this.arm();[0,1].forEach(j=>this.to(j,{k:'st',...this.data()}));if(this.g.in_checkmate())this.end(i,'mate');else if(this.g.in_draw()||this.g.in_stalemate()||this.g.in_threefold_repetition()||this.g.insufficient_material())this.end(-1,'draw')}}
const ROUND=TEST?60000:150000;
class SpellM extends Match{constructor(a,b){super('spell',a,b);this.fac=[a.want,b.want];this.score=[0,0];this.used=new Set;this.deal()}
 deal(){do this.word=pick(ANSWERS);while(this.used.has(this.word));this.used.add(this.word);this.rows=[[],[]];this.best=[0,0];this.pause=false;this.ends=Date.now()+ROUND;clearTimeout(this.tm);this.tm=setTimeout(()=>this.over(-1),ROUND);const no=[...'etaoinsrhldcum'].filter(c=>!this.word.includes(c)).sort(()=>Math.random()-.5).slice(0,2);this.tip=this.fac.map(f=>f==='vowel'?{vowels:[...this.word].filter(c=>'aeiou'.includes(c)).length}:f==='typo'?{out:no}:{})}
 data(i){return{fac:[this.fac[i],this.fac[1-i]],score:[this.score[i],this.score[1-i]],rows:this.rows[i],theirs:this.rows[1-i].map(r=>r.m),tip:this.tip[i],ms:this.ends-Date.now()}}
 stop(){clearTimeout(this.tm)}
 line(i){return`Final score ${this.score[i]} to ${this.score[1-i]}.`}
 over(w){if(this.done||this.pause)return;this.pause=true;clearTimeout(this.tm);if(w>=0)this.score[w]++;[0,1].forEach(i=>this.to(i,{k:'round',word:this.word,won:w<0?null:w===i,score:[this.score[i],this.score[1-i]]}));this.tm=setTimeout(()=>{if(w>=0&&this.score[w]===2)return this.end(w,'words');if(this.used.size>=9)return this.end(this.score[0]===this.score[1]?-1:this.score[0]>this.score[1]?0:1,'words');this.deal();[0,1].forEach(i=>this.to(i,{k:'deal',...this.data(i)}))},TEST?100:2600)}
 msg(i,m){if(m.k==='resign')return this.end(1-i,'resign');if(m.k!=='guess'||this.pause||this.rows[i].length>5)return;const g=String(m.w||'').toLowerCase();if(!/^[a-z]{5}$/.test(g)||!GUESSES.has(g))return this.to(i,{k:'no',w:g.slice(0,5)});const r=mark(g,this.word),n=[...r].filter(c=>c==='g').length,fresh=n>this.best[i];this.best[i]=Math.max(n,this.best[i]);this.rows[i].push({w:g,m:r});this.to(i,{k:'row',w:g,m:r});this.to(1-i,{k:'their',m:r});if(g===this.word)return this.over(i);if(fresh&&this.fac[1-i]!=='silent'&&this.rows[1-i].length){this.to(1-i,{k:'ink',ms:this.fac[i]==='hard'?9000:4500});this.to(i,{k:'inked'})}if(this.rows[0].length>5&&this.rows[1].length>5)this.over(-1)}}
class BlobM extends Match{constructor(a,b){super('blob',a,b);this.seed=Math.random()*2**31|0;this.pts=[0,0];this.sent=[0,0];this.tm=setTimeout(()=>this.end(this.pts[0]===this.pts[1]?-1:this.pts[0]>this.pts[1]?0:1,'time'),6e5)}
 data(){return{seed:this.seed}}
 stop(){clearTimeout(this.tm)}
 msg(i,m){if(m.k==='resign')return this.end(1-i,'resign');if(m.k==='dead')return this.end(1-i,'buried');
  if(m.k==='g'){const n=Math.max(0,Math.min(m.n|0,72)),most=30+(Date.now()-this.at)/1000*6;this.sent[i]+=n;if(n&&this.sent[i]<=most)this.to(1-i,{k:'g',n})} // more junk than anyone could earn is ignored
  if(m.k==='b'&&typeof m.b==='string'&&/^[0-5]{84}$/.test(m.b)){this.pts[i]=Math.max(this.pts[i],Math.min(m.s|0,(Date.now()-this.at)/1000*900));this.to(1-i,{k:'b',b:m.b,s:this.pts[i]})}}}
const KIND={chess:ChessM,spell:SpellM,blob:BlobM};
const leaveQ=s=>{for(const k in queues){const i=queues[k].indexOf(s);if(i>=0)queues[k].splice(i,1)}s.q=null};
function queue(s,game,want){if(!queues[game]||s.match)return;leaveQ(s);if(game==='spell'){s.want=C.FACTIONS.includes(want)?want:'vowel'}const q=queues[game],i=q.findIndex(o=>o.uid!==s.uid&&!o.blocks.includes(s.uid)&&!s.blocks.includes(o.uid)&&o.readyState===1);if(i<0){q.push(s);s.q=game;send(s,{t:'waiting',game,online:conns.size});return}const o=q.splice(i,1)[0];o.q=null;new KIND[game](o,s).begin()}

/* ---------- chat ---------- */
const strikes=new Map;
function talk(s,x){const u=user(s.uid);if(!u)return;const no=canTalk(u);if(no)return send(s,{t:'note',x:no});if(D.setting('chat')==='closed'&&u.role==='player')return send(s,{t:'note',x:'Chat is closed right now.'});const n=Date.now();s.said=(s.said||[]).filter(t=>n-t<20000);if(!TEST&&(n-(s.said.at(-1)||0)<1200||s.said.length>=8))return send(s,{t:'note',x:'Slow down a second.'});const r=F.check(x);
 if(!r.ok){if(r.why)send(s,{t:'note',x:r.why});if(r.strike){const k=(strikes.get(u.id)||[]).filter(t=>n-t<6e5);k.push(n);strikes.set(u.id,k);if(k.length>=3&&u.role==='player'){strikes.delete(u.id);D.run('UPDATE users SET muted=? WHERE id=?',n+36e5,u.id);log('Auto filter','muted for 1 h',u.name,'Three refused messages in ten minutes');send(s,{t:'note',x:'You are muted for an hour because of repeated rule-breaking messages.'})}}return}
 if(r.text===s.lastText&&n-(s.said.at(-1)||0)<30000)return send(s,{t:'note',x:'You just said that.'});s.lastText=r.text;s.said.push(n);if(r.priv)send(s,{t:'note',x:'Links and personal details are taken out to keep everyone safe.'});chat(store(u,r.text))}

/* ---------- sockets ---------- */
const top=()=>D.all('SELECT id FROM users WHERE banned<? ORDER BY pts DESC LIMIT 30',Date.now()).map(r=>pub(user(r.id)));
server.on('upgrade',(req,sock,head)=>{const no=c=>{sock.write(`HTTP/1.1 ${c}\r\nConnection: close\r\n\r\n`);sock.destroy()};if(req.url!=='/live'||!sameSite(req))return no('403 Forbidden');const t=cookie(req),u=byToken(t);if(!u)return no('401 Unauthorized');if((conns.get(u.id)?.size||0)>=4)return no('429 Too Many Requests');wss.handleUpgrade(req,sock,head,s=>{s.sess=sha(t);join(s,u)})});
function join(s,u){s.uid=u.id;s.role=u.role;s.blocks=u.blocks;s.alive=true;const first=!conns.has(u.id);if(first)conns.set(u.id,new Set);conns.get(u.id).add(s);D.run('UPDATE users SET seen=? WHERE id=?',Date.now(),u.id);
 const people=new Map(top().map(p=>[p.uid,p]));for(const id of conns.keys()){const x=user(id);if(x)people.set(id,pub(x))}
 send(s,{t:'hello',players:[...people.values()],online:[...conns.keys()],chat:history(),open:D.setting('chat')!=='closed',war:war(),reports:u.role==='player'?0:D.get('SELECT COUNT(*) n FROM reports WHERE open=1').n});
 if(first)each(o=>o!==s&&send(o,{t:'in',p:pub(u)}));
 let bucket=60,last=Date.now();
 s.on('pong',()=>s.alive=true);s.on('error',()=>{});
 s.on('message',raw=>{const n=Date.now();bucket=Math.min(60,bucket+(n-last)/1000*20);last=n;if(--bucket<0)return s.close(1008,'too fast');let m;try{m=JSON.parse(raw)}catch{return}if(!m||typeof m!=='object')return;
  try{if(m.t==='chat')talk(s,m.x);else if(m.t==='queue')queue(s,m.game,m.want);else if(m.t==='unqueue')leaveQ(s);else if(m.t==='m'&&s.match&&s.match.id===m.id)s.match.msg(s.seat,m);
   else if(m.t==='resume'){const g=[...matches].find(g=>g.id===m.id),i=g?g.uid.indexOf(s.uid):-1;if(i>=0&&!g.s[i])g.back(i,s);else if(!g)send(s,{t:'lost',id:m.id})}}catch(e){console.error('live',e)}});
 s.on('close',()=>{leaveQ(s);if(s.match)s.match.left(s.seat);const set=conns.get(s.uid);set?.delete(s);if(set&&!set.size){conns.delete(s.uid);all({t:'out',uid:s.uid})}})}
const beat=setInterval(()=>each(s=>{if(!s.alive)return s.terminate();s.alive=false;s.ping()}),25000);beat.unref();
return{all,tell,staff,store,chat,player:p=>all({t:'player',p}),war:warOut,blocks:(uid,b)=>conns.get(uid)?.forEach(s=>s.blocks=b),
 kick(uid,quiet,sess){conns.get(uid)?.forEach(s=>{if(sess&&s.sess!==sess)return;if(!quiet)send(s,{t:'kicked'});s.close(4001,'signed out')})},matches,
 stop(){clearInterval(beat);clearTimeout(warT);for(const m of matches){m.done=true;m.stop?.();m.gone.forEach(clearTimeout)}each(s=>s.terminate());wss.close()}}};

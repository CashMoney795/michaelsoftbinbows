// The browser's side of the server: accounts, saved progress, live chat and live matches.
{
const N={live:false,me:null,open:true,players:new Map(),online:new Set(),war:{},lives:[],reports:0,on:{},busy:0};
const fire=(k,...a)=>N.on[k]?.(...a);
N.post=async(path,body={})=>{let r,j;try{r=await fetch('/api/'+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});j=await r.json()}catch{return{error:'Cannot reach Skylobby. Check your connection.',offline:true}}if(j.signedOut&&N.live)fire('signedOut');return j};
N.take=me=>{if(me&&me.uid){N.me=me;N.live=true}};
// Shop and result calls go one at a time, so the newest answer always wins.
let chain=Promise.resolve();N.op=(op,a)=>{N.busy++;const p=chain.then(()=>N.post('op/'+op,a)).then(r=>{N.busy--;if(r.me){N.take(r.me);if(!N.busy)fire('me')}return r});chain=p.catch(()=>{});return p};
N.refresh=async()=>{const m=await N.post('me');if(m.uid){N.take(m);fire('me')}return m};
let ws,tries=0,want=false,timer=0,M=null,finding=null;
N.send=o=>ws?.readyState===1&&(ws.send(JSON.stringify(o)),true);
N.connect=()=>{want=true;clearTimeout(timer);if(ws&&ws.readyState<2)return;ws=new WebSocket((location.protocol==='https:'?'wss://':'ws://')+location.host+'/live');
 ws.onopen=()=>{tries=0;if(M)N.send({t:'resume',id:M.id});if(finding&&!finding.how)N.send({t:'queue',game:finding.game,want:finding.want});else if(finding)hear({t:'noinvite',x:'The connection dropped. Try again.'})};
 ws.onmessage=e=>{let m;try{m=JSON.parse(e.data)}catch{return}hear(m)};
 ws.onclose=e=>{N.online.clear();fire('link',false);if(!want||e.code===4001)return;timer=setTimeout(N.connect,Math.min(20000,800*2**tries++)+Math.random()*600)}};
N.disconnect=()=>{want=false;clearTimeout(timer);M=null;finding=null;ws?.close();N.live=false;N.me=null;N.players.clear();N.online.clear()};
function hear(m){switch(m.t){
 case'hello':N.players=new Map(m.players.map(p=>[p.uid,p]));N.online=new Set(m.online);N.open=m.open;N.war=m.war;N.lives=m.lives||[];N.rate=m.rate||1;N.reports=m.reports;fire('hello',m);break;
 case'in':N.players.set(m.p.uid,m.p);N.online.add(m.p.uid);fire('players');break;
 case'out':N.online.delete(m.uid);fire('players');break;case'gone':N.players.delete(m.uid);N.online.delete(m.uid);fire('players');break;
 case'player':N.players.set(m.p.uid,m.p);fire('players');break;
 case'chat':N.players.set(m.m.by.uid,m.m.by);fire('chat',m.m);break;case'del':fire('del',m.id);break;case'note':fire('note',m.x);break;
 case'open':N.open=m.open;fire('open');break;case'big':fire('big',m);break;case'party':fire('party',m.by);break;case'war':N.war=m.war;fire('war');break;
 case'reports':N.reports=m.n;fire('reports');break;case'me':N.refresh();break;case'kicked':want=false;fire('signedOut');break;
 case'rate':N.rate=m.rate;fire('rate');break;case'cleared':fire('cleared');break;case'lives':N.lives=m.list;fire('lives');break;case'emote':fire('emote',m);break;case'invite':fire('invite',m);break;case'uninvite':fire('uninvite',m.id);break;
 case'noinvite':{const f=finding;if(f?.how){finding=null;f.no?.(m.x)}else fire('note',m.x);break}
 case'watching':case'view':case'watchend':fire('watch',m);break;
 case'room':case'roomno':case'rooms':case'urchin':case'urchinno':case'urchinend':fire('room',m);break;
 case'waiting':finding?.waiting?.(m);break;
 case'match':if(M&&M.id===m.id){M.hear?.({k:'again',data:m.data});break}{const f=finding;finding=null;M={id:m.id,seat:m.seat,opp:m.opp,data:m.data,send:o=>N.send({t:'m',id:m.id,...o}),hear:null,q:[],on(fn){this.hear=fn;this.q.splice(0).forEach(fn)},leave(){if(M===this){this.send({k:'resign'});M=null}}};f?.found(M)}break;
 case'm':if(M&&M.id===m.id)M.hear?M.hear(m):M.q.push(m);break;
 case'over':N.take(m.me);if(M&&M.id===m.id){const x=M;M=null;x.over?.(m)}fire('me');break;
 case'lost':if(M&&M.id===m.id){const x=M;M=null;x.over?.({won:false,why:'lost',got:0,earned:[],line:''})}break}}
// how is empty for the open queue, or an invite / answer message for a challenge.
N.find=(game,want,h,how)=>{finding={game,want,how,...h};N.send(how?{...how,game,want}:{t:'queue',game,want});return()=>{if(finding){finding=null;N.send({t:'unqueue'})}}};
window.Net=N;
}

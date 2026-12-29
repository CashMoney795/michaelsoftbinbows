// Chess opponent. Runs in a worker so the page never stutters while it thinks.
importScripts('chess-rules.js');
const V={p:100,n:320,b:330,r:500,q:900,k:0};
const T={p:'0000000055555555113223110012210000022000101001101221122100000000',n:'0123321012344321234554322346643223466432234554321234432101233210',b:'1111111112222221123443211224422112444421144444411311113111111111',r:'2222222244444444022222200222222002222220022222200222222022233222',q:'1112211112222221123333212233332222333322123333211222222111122111',k:'0000000000000000000000000000000000000000100000014400004456200265'},W={p:10,n:12,b:8,r:6,q:5,k:9};
let nodes=0,end=0;
function ev(g){let s=0;const b=g.board();for(let r=0;r<8;r++)for(let c=0;c<8;c++){const p=b[r][c];if(!p)continue;const i=p.color==='w'?r*8+c:(7-r)*8+c,v=V[p.type]+(+T[p.type][i])*W[p.type];s+=p.color===g.turn()?v:-v}return s}
const ord=m=>(m.captured?10*V[m.captured]-V[m.piece]:0)+(m.promotion?800:0);
function quiet(g,a,b,d){const e=ev(g);if(d===0||e>=b)return e;if(e>a)a=e;for(const m of g.moves({verbose:true}).filter(m=>m.captured).sort((x,y)=>ord(y)-ord(x))){g.move(m);const s=-quiet(g,-b,-a,d-1);g.undo();if(s>=b)return s;if(s>a)a=s}return a}
function search(g,d,a,b,ply){if((++nodes&63)===0&&Date.now()>end)throw 'time';if(d===0)return quiet(g,a,b,2);const ms=g.moves({verbose:true});if(!ms.length)return g.in_check()?-1e5+ply:0;if(ply&&g.insufficient_material())return 0;ms.sort((x,y)=>ord(y)-ord(x));let best=-1e9;for(const m of ms){g.move(m);const s=-search(g,d-1,-b,-a,ply+1);g.undo();if(s>best)best=s;if(s>a)a=s;if(a>=b)break}return best}
// How strong each rival plays: how much they misjudge, how far ahead they look, how long they may think.
const L={dewey:[330,1,300],kevin:[210,1,400],gale:[120,2,900],wattson:[70,2,1100],rhonda:[40,3,1400],orin:[14,3,1900],abyssa:[6,4,2300],moss:[1,5,3000]};
onmessage=e=>{const{fen,level,coach,id}=e.data,g=new Chess(fen),ms=g.moves({verbose:true}).sort((x,y)=>ord(y)-ord(x));if(!ms.length)return postMessage({id,none:true});let pick=ms[0],score=0;nodes=0;
 const[blur,max,time]=coach?[0,3,e.data.time||900]:L[level]||L.gale;end=Date.now()+time;
 // Kevin sometimes simply does not notice what is going on.
 if(level==='kevin'&&!coach&&Math.random()<.18){const m=ms[Math.random()*ms.length|0];return postMessage({id,from:m.from,to:m.to})}
 const jit=ms.map(()=>Math.random()*blur);
 try{for(let d=1;d<=max;d++){let b=-1e9,p=null;ms.forEach((m,i)=>{g.move(m);let s;try{s=-search(g,d-1,-1e9,-(b-blur),1)+jit[i]}finally{g.undo()}if(s>b){b=s;p=m}});if(p){pick=p;score=b;const k=ms.indexOf(p);ms.unshift(...ms.splice(k,1));jit.unshift(...jit.splice(k,1))}}}catch(x){if(x!=='time')throw x}
 postMessage({id,from:pick.from,to:pick.to,score})};

// Chess opponent. Runs in a worker so the page never stutters while it thinks.
importScripts('chess-rules.js');
const V={p:100,n:320,b:330,r:500,q:900,k:0};
const T={p:'0000000055555555113223110012210000022000101001101221122100000000',n:'0123321012344321234554322346643223466432234554321234432101233210',b:'1111111112222221123443211224422112444421144444411311113111111111',r:'2222222244444444022222200222222002222220022222200222222022233222',q:'1112211112222221123333212233332222333322123333211222222111122111',k:'0000000000000000000000000000000000000000100000014400004456200265'},W={p:10,n:12,b:8,r:6,q:5,k:9};
let nodes=0,end=0;
function ev(g){let s=0;const b=g.board();for(let r=0;r<8;r++)for(let c=0;c<8;c++){const p=b[r][c];if(!p)continue;const i=p.color==='w'?r*8+c:(7-r)*8+c,v=V[p.type]+(+T[p.type][i])*W[p.type];s+=p.color===g.turn()?v:-v}return s}
const ord=m=>(m.captured?10*V[m.captured]-V[m.piece]:0)+(m.promotion?800:0);
function quiet(g,a,b,d){const e=ev(g);if(d===0||e>=b)return e;if(e>a)a=e;for(const m of g.moves({verbose:true}).filter(m=>m.captured).sort((x,y)=>ord(y)-ord(x))){g.move(m);const s=-quiet(g,-b,-a,d-1);g.undo();if(s>=b)return s;if(s>a)a=s}return a}
function search(g,d,a,b,ply){if((++nodes&63)===0&&Date.now()>end)throw 'time';if(d===0)return quiet(g,a,b,2);const ms=g.moves({verbose:true});if(!ms.length)return g.in_check()?-1e5+ply:0;if(ply&&g.insufficient_material())return 0;ms.sort((x,y)=>ord(y)-ord(x));let best=-1e9;for(const m of ms){g.move(m);const s=-search(g,d-1,-b,-a,ply+1);g.undo();if(s>best)best=s;if(s>a)a=s;if(a>=b)break}return best}
onmessage=e=>{const{fen,level}=e.data,g=new Chess(fen),ms=g.moves({verbose:true}).sort((x,y)=>ord(y)-ord(x));let pick=ms[0];
 const blur={easy:260,medium:45,hard:4}[level],max={easy:1,medium:2,hard:4}[level];end=Date.now()+{easy:500,medium:1500,hard:2600}[level];
 const jit=ms.map(()=>Math.random()*blur);
 try{for(let d=1;d<=max;d++){let b=-1e9,p=null;ms.forEach((m,i)=>{g.move(m);let s;try{s=-search(g,d-1,-1e9,-(b-blur),1)+jit[i]}finally{g.undo()}if(s>b){b=s;p=m}});if(p)pick=p}}catch(x){if(x!=='time')throw x}
 postMessage({from:pick.from,to:pick.to})};

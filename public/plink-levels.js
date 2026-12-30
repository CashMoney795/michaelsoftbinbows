// Plinkadilly's 25 levels, built from a few shapes. The board is 600 wide and 640 tall; pegs live between y 120 and 560.
(root=>{
const T=Math.PI*2;
// A level is a list of pieces: round pegs {x,y} and bricks {x,y,a,w}. mv makes a piece move: ['x'|'y',distance,speed,phase] or ['o',cx,cy,speed] to orbit.
class Mk{constructor(){this.p=[]}
 add(x,y,o={}){const r=o.w?o.w/2+6:14;if(x<26||x>574||y<96||y>574)return this;if(!o.w&&this.p.some(q=>!q.w&&Math.hypot(q.x-x,q.y-y)<24.5))return this;if(!o.free&&this.p.some(q=>Math.hypot(q.x-x,q.y-y)<(r+(q.w?q.w/2+6:14))*(o.w||q.w?.72:1)))return this;const{free,...k}=o;this.p.push({x,y,...k});return this}
 row(x,y,n,dx,dy=0,o){for(let i=0;i<n;i++)this.add(x+i*dx,y+(typeof dy==='function'?dy(i):i*dy),typeof o==='function'?o(i):o);return this}
 grid(x,y,c,r,dx,dy,o){for(let j=0;j<r;j++)this.row(x+(j%2)*dx/2,y+j*dy,c-(j%2),dx,0,typeof o==='function'?i=>o(i,j):o);return this}
 ring(cx,cy,r,n,o,from=0,to=T){const full=to-from>=T-.01;for(let i=0;i<n;i++){const a=from+(to-from)*i/(full?n:n-1);this.add(cx+Math.cos(a)*r,cy+Math.sin(a)*r,typeof o==='function'?o(i,a):o)}return this}
 // Bricks laid end to end along a curve
 arc(cx,cy,r,from,to,n,o={}){const w=Math.abs(to-from)*r/n-3;for(let i=0;i<n;i++){const a=from+(to-from)*(i+.5)/n;this.add(cx+Math.cos(a)*r,cy+Math.sin(a)*r,{a:a+Math.PI/2,w,free:true,...o})}return this}
 line(x1,y1,x2,y2,n,o={}){const w=Math.hypot(x2-x1,y2-y1)/n-3,a=Math.atan2(y2-y1,x2-x1);for(let i=0;i<n;i++)this.add(x1+(x2-x1)*(i+.5)/n,y1+(y2-y1)*(i+.5)/n,{a,w,free:true,...o});return this}
 // Mirror everything drawn so far left to right
 mirror(){for(const{x,y,...q}of[...this.p])if(Math.abs(x-300)>8)this.add(600-x,y,{...q,...(q.a!==undefined?{a:Math.PI-q.a}:{}),...(q.mv?{mv:q.mv[0]==='x'?['x',-q.mv[1],q.mv[2],q.mv[3]]:q.mv[0]==='o'?['o',600-q.mv[1],q.mv[2],-q.mv[3]]:q.mv}:{}),free:true});return this}}
const spin=(cx,cy,s)=>({mv:['o',cx,cy,s]});
const heart=(k,cx,cy)=>t=>[cx+k*16*Math.sin(t)**3,cy-k*(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t))];
// [name, tip, balls, suns, builder]
const L=[
['First light','Point, click, and see what happens.',12,10,m=>m.grid(62,190,10,7,53,50)],
['Sunny side up','The yolk is worth the trip.',12,10,m=>m.ring(300,330,34,6).ring(300,330,80,13).ring(300,330,140,22).ring(300,330,205,30,{},.15,T/2-.15)],
['Two hills','Bricks are long pegs. Roll along them for more.',12,12,m=>m.arc(165,470,120,-Math.PI,0,10).arc(435,470,120,-Math.PI,0,10).ring(165,470,62,8,{},-Math.PI,0).ring(435,470,62,8,{},-Math.PI,0).row(60,190,10,53,i=>Math.sin(i*1.1)*22).row(86,250,9,53,i=>Math.sin(i*1.1+.6)*22)],
['Dandelion','Blow.',13,9,m=>{for(let k=0;k<13;k++){const a=-Math.PI*k/12;for(let j=2;j<6;j++)m.add(300+Math.cos(a)*j*38,340+Math.sin(a)*j*38)}m.row(300,380,5,0,40).line(300,520,210,470,3).line(300,520,390,470,3)}],
['The big wheel','Everything here turns. Lead your shot.',12,11,m=>m.ring(300,340,175,24,spin(300,340,.32)).ring(300,340,115,16,spin(300,340,-.45)).ring(300,340,52,8,spin(300,340,.8)).row(60,540,3,40,8).row(460,556,3,40,-8)],
['Waterfall','Follow the water down.',11,10,m=>{for(let i=0;i<5;i++)m.line(40+i*20,170+i*78,250+i*8,205+i*78,5).row(70+i*20,145+i*78,5,44,7);m.mirror()}],
['Snack time','A pretzel, roughly.',11,14,m=>m.arc(200,300,95,0,T,16).arc(400,300,95,0,T,16).ring(200,300,50,8).ring(400,300,50,8).row(120,455,8,52,i=>Math.sin(i/7*Math.PI)*60).row(300,170,3,0,42)],
['Love letter','Aim for the middle of it.',11,13,m=>{const f=heart(14.5,300,320),g=heart(8,300,312);for(let i=0;i<38;i++)m.add(...f(i/38*T));for(let i=0;i<20;i++)m.add(...g(i/20*T));m.ring(300,300,30,5)}],
['Elevators','Up. Down. Repeat.',11,15,m=>{for(let c=0;c<6;c++)for(let j=0;j<5;j++)m.add(75+c*90,210+j*64,{mv:['y',34,.9,c%2?0:Math.PI]});m.row(120,560,5,90)}],
['Umbrella weather','The handle is the hard part.',11,10,m=>m.arc(300,330,215,-Math.PI,0,20).ring(300,330,170,18,{},-Math.PI+.1,-.1).ring(300,330,120,13,{},-Math.PI+.1,-.1).row(300,250,6,0,42).arc(270,500,30,0,Math.PI,4)],
['Pinball blood','Bounce off the sides for the outer lanes.',11,12,m=>m.line(60,200,150,330,5).line(60,420,150,330,5).ring(105,265,20,4).row(200,170,3,40,30).ring(210,430,44,9).row(300,150,9,0,48).mirror()],
['DNA','Two strands. They are related.',11,11,m=>{for(let i=0;i<24;i++){const y=130+i*18.5,a=i*.42;m.add(300+Math.sin(a)*150,y).add(300-Math.sin(a)*150,y);if(i%3===1)m.line(300+Math.sin(a)*120,y,300-Math.sin(a)*120,y,3)}}],
['Clockwork','Three gears, one idea.',11,12,m=>m.ring(170,250,88,13,spin(170,250,.5)).ring(170,250,40,6,spin(170,250,.5)).ring(430,250,88,13,spin(430,250,-.5)).ring(430,250,40,6,spin(430,250,-.5)).ring(300,445,96,15,spin(300,445,.42)).ring(300,445,44,7,spin(300,445,.42))],
['Fish out of water','It is fine. It is a level.',11,14,m=>m.arc(265,330,150,.45,T-.45,24).ring(265,330,96,15).ring(200,300,18,1).line(400,265,540,200,5).line(400,395,540,460,5).row(540,235,5,0,48).row(455,330,2,40)],
['Stadium','Loud, round, and mostly seats.',11,15,m=>{for(let r=0;r<4;r++)m.ring(300,170,150+r*62,12+r*3,{},.25,Math.PI-.25);m.arc(300,170,95,.1,Math.PI-.1,9)}],
['Mood swings','Left, right, left, right.',11,16,m=>{for(let r=0;r<7;r++)m.row(110,170+r*58,8,54,0,{mv:['x',(r%2?1:-1)*52,.9,r*.5]})}],
['Wine glass','Handle with care.',11,16,m=>m.arc(300,190,170,.05,Math.PI-.05,18).ring(300,190,118,13,{},.1,Math.PI-.1).ring(300,190,66,7,{},.15,Math.PI-.15).row(300,395,4,0,38).line(200,555,400,555,7).row(70,330,4,0,58).row(530,330,4,0,58)],
['Spiral out of control','There is a way in.',11,19,m=>{for(let i=0;i<58;i++){const a=i*.4,r=18+i*3.75;m.add(300+Math.cos(a)*r*1.12,340+Math.sin(a)*r*.98)}}],
['Turnstiles','They only look closed.',11,14,m=>{for(const[x,y,s]of[[150,240,.7],[450,240,-.7],[300,380,.6],[150,510,-.7],[450,510,.7]])for(let k=0;k<4;k++)for(let j=1;j<4;j++)m.add(x+Math.cos(k*T/4)*j*27,y+Math.sin(k*T/4)*j*27,spin(x,y,s));m.row(300,150,3,0,40).row(55,380,3,42).row(461,380,3,42)}],
['Butterfly','Wings first.',11,12,m=>m.ring(170,250,100,15).ring(170,250,56,9).ring(190,450,70,11).ring(190,450,32,5).line(286,160,230,110,2).mirror().row(300,190,9,0,42)],
['The staircase','Down is easy. Mostly.',11,20,m=>{for(let i=0;i<7;i++)m.line(50+i*74,190+i*52,112+i*74,190+i*52,2).row(60+i*74,160+i*52,2,42);for(let i=0;i<5;i++)m.row(60+i*60,320+i*52,2,-34,30).row(340+i*50,150+i*44,3,48,-12)}],
['Snow globe','Do not shake.',11,12,m=>{m.arc(300,330,225,-Math.PI*1.16,Math.PI*.16,30);for(let i=0;i<44;i++){const a=i*2.4,r=26*Math.sqrt(i);m.add(300+Math.cos(a)*r,320+Math.sin(a)*r)}m.line(120,560,480,560,11)}],
['Traffic','Look both ways.',11,23,m=>{for(let r=0;r<5;r++)for(let i=0;i<5;i++)m.add(100+i*100,190+r*84,{a:0,w:62,mv:['x',(r%2?1:-1)*66,1.05+r*.09,r]});for(let r=0;r<4;r++)m.row(75,232+r*84,9,56)}],
['Orbit','Keep a respectful distance.',11,17,m=>m.ring(300,330,30,5,spin(300,330,1)).ring(300,330,92,11,spin(300,330,-.7)).ring(300,330,150,17,spin(300,330,.45)).ring(300,330,208,24,spin(300,330,-.3)).row(40,140,3,34,12).row(492,164,3,34,-12)],
['Last light','Everything you know, all at once.',11,25,m=>{m.ring(300,250,100,14,spin(300,250,.5)).ring(300,250,50,8,spin(300,250,-.8)).arc(120,430,80,-Math.PI,0,7).arc(480,430,80,-Math.PI,0,7).ring(120,430,36,5,{},-Math.PI,0).ring(480,430,36,5,{},-Math.PI,0).row(60,180,3,0,56,{mv:['x',18,1.2,0]}).row(540,180,3,0,56,{mv:['x',-18,1.2,0]});m.row(66,520,10,52,i=>Math.sin(i*1.2)*16).row(250,430,3,50)}]
];
const seeded=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
// Same layout every time; which pegs are suns changes with every try, but no two suns crowd each other.
function build(i,rnd=Math.random){const[name,tip,balls,suns,f]=L[i],m=new Mk;f(m);const p=m.p.map(q=>({...q,k:'b',x0:q.x,y0:q.y})),s=[...p].sort(()=>rnd()-.5);const got=[];for(const gap of[62,44,26,0]){for(const q of s){if(got.length>=suns)break;if(q.k==='b'&&got.every(g=>Math.hypot(g.x-q.x,g.y-q.y)>gap)){q.k='s';got.push(q)}}}s.filter(q=>q.k==='b'&&!q.w).slice(0,2).forEach(q=>q.k='p');return{name,tip,balls,suns:got.length,pegs:p}}
const X={L,build,seeded,WORLDS:['Meadow','Weekend','Machinery','Curiosities','High noon']};
if(typeof module!=='undefined'&&module.exports)module.exports=X;else root.PLINK=X;
})(globalThis);

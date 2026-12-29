// Plinkadilly: aim, drop, light the pegs.
{
const W=600,H=640,R=9,PR=11,DT=1/120;
function board(){const p=[],add=(x,y,mv)=>{if(x>28&&x<W-28&&!p.some(q=>(q.x-x)**2+(q.y-y)**2<900))p.push({x,y,k:'b',...(mv?{mv,x0:x}:{})})},v=Math.random()*6|0;
 if(v===0)for(let r=0;r<7;r++)for(let c=0;c<10;c++)add(48+c*56+(r%2)*28,170+r*50+Math.sin(c*.8)*16);
 if(v===1){for(const[cx,cy]of[[160,260],[440,260],[300,430]])for(const[rad,n]of[[34,6],[78,13]])for(let i=0;i<n;i++)add(cx+Math.cos(i/n*6.283)*rad,cy+Math.sin(i/n*6.283)*rad);for(let i=0;i<5;i++){add(50+i*28,480+i*18);add(550-i*28,480+i*18)}for(let i=0;i<5;i++)add(300,160+i*36)}
 if(v===2)for(let r=0;r<6;r++)for(let i=0;i<13;i++)add(40+i*43,190+r*58+Math.sin(i*.55+r)*30);
 if(v===3){for(let i=0;i<46;i++){const a=i*.42,r=22+i*4.6;add(300+Math.cos(a)*r*1.12,340+Math.sin(a)*r*.98)}}
 if(v===4){for(let i=0;i<40;i++){const t=i/40*6.283;add(300+14.5*16*Math.sin(t)**3,330-14.5*(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t)))}for(let i=0;i<16;i++){const t=i/16*6.283;add(300+6*16*Math.sin(t)**3,320-6*(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t)))}}
 if(v===5)for(let r=0;r<6;r++)for(let c=0;c<8;c++)add(104+c*56,180+r*62,r%2?1:-1);
 const s=[...p].sort(()=>Math.random()-.5);s.slice(0,14).forEach(q=>q.k='s');s.slice(14,16).forEach(q=>q.k='p');return p}
const launch=a=>({x:300+Math.cos(a)*54,y:34+Math.sin(a)*54,vx:Math.cos(a)*560,vy:Math.sin(a)*560,t:0,still:0});
// One physics step, shared by the real ball, the aim guide and the rival's planning.
function step(b,pegs,hit){b.t+=DT;b.vy+=620*DT;b.x+=b.vx*DT;b.y+=b.vy*DT;if(b.x<R){b.x=R;b.vx=Math.abs(b.vx)*.85}if(b.x>W-R){b.x=W-R;b.vx=-Math.abs(b.vx)*.85}if(b.y<R){b.y=R;b.vy=Math.abs(b.vy)*.8}
 for(const p of pegs){if(p.gone)continue;const dx=b.x-p.x,dy=b.y-p.y,d2=dx*dx+dy*dy;const Q=(b.big?R*2.1:R)+PR;if(d2<Q*Q){const d=Math.sqrt(d2)||1,nx=dx/d,ny=dy/d,v=b.vx*nx+b.vy*ny;b.x=p.x+nx*Q;b.y=p.y+ny*Q;if(v<0){b.vx-=1.78*v*nx;b.vy-=1.78*v*ny}hit(p)}}}
const pic=k=>Buddy.pic('k/'+k),put=(x,k,cx,cy,s,r=1)=>{const m=pic(k);if(m.complete&&m.naturalWidth)x.drawImage(m,cx-s/2,cy-s*r/2,s,s*r)};
// Whoever comes along lends you their power. Green pegs set it off.
const POWERS={gale:['Updraft','The ball is thrown back up for another pass.'],kevin:['Lag','Two copies of the ball arrive late.'],wattson:['Short circuit','Zaps the two nearest suns.'],orin:['Safety net','The floor bounces the ball back, twice.'],moss:['Gather moss','The ball rolls big and slow for a while.']};
Sky.register({id:'plink',name:'Plinkadilly',blurb:'One ball, sixty pegs, zero dignity.',about:'Aim, let go, and watch it bounce. Suns are worth the most, green pegs set off your helper\'s power, and landing in the moving bucket gives the ball back.',
modes:[{id:'pve',name:'Catch the suns',blurb:'Light all 14 suns with nine balls. Bring a helper with a power.',ask:'Who is helping you?',choices:()=>Object.entries(POWERS).map(([k,p])=>({id:k,name:`${Cast.by[k].name}: ${p[0]}`,blurb:p[1],icon:Buddy(Cast.by[k])}))},{id:'pvp',rival:true,ask:'Who are you playing?',name:'Shot for shot',blurb:'Share one board with a rival, five shots each. Highest score wins.'}],
start(el,mode,api,ch){
 const solo=mode==='pve',foe=solo?null:api.bot();el.innerHTML=`<div class="plk"><canvas id="pk" tabindex="0" aria-label="Plinkadilly board. Left and right arrows aim, space fires."></canvas><div class="side"></div></div><p class="note" aria-live="polite"></p>`;
 const mug=['','yay'].map(m=>Buddy.img(api.me(),m));const cv=el.querySelector('canvas'),x=cv.getContext('2d'),side=el.querySelector('.side'),note=el.querySelector('.note'),dpr=Math.min(2,devicePixelRatio||1);cv.width=W*dpr;cv.height=H*dpr;
 let slow=0,sparks=[],rings=[];const CO={s:'#ffd21c',b:'#7ad8ff',p:'#8af04a',v:'#c88aff'},spark=(p,n)=>{rings.push({x:p.x,y:p.y,t:0,c:CO[p.k]});for(let i=0;i<n&&sparks.length<160;i++){const a=Math.random()*6.3,s=60+Math.random()*190;sparks.push({x:p.x,y:p.y,vx:Math.cos(a)*s,vy:Math.sin(a)*s-60,t:0,c:CO[p.k]})}};let alive=true,pegs=board(),aim=1.57,ball=null,extra=[],bolts=[],net=0,turn=0,balls=solo?9:5,shots=[5,5],score=[0,0],lit=[],combo=0,buck=300,bt=0,pops=[],last=0,acc=0,guide=[],plan=null,over=false;
 const suns=()=>pegs.filter(p=>p.k==='s'&&!p.gone&&!p.lit).length;
 const hud=()=>{side.innerHTML=solo?`<div class="box"><small>Balls left</small><div class="num">${balls}</div></div><div class="box"><small>Suns left</small><div class="num">${suns()}</div></div><div class="box"><small>Score</small><div class="num">${score[0]}</div></div>`:`<div class="box"><small>You, ${shots[0]} left</small><div class="num">${score[0]}</div></div><div class="box"><small>${api.esc(foe.name)}, ${shots[1]} left</small><div class="num">${score[1]}</div></div>`};
 function hit(p){if(p.lit){if(++p.n>14)p.gone=true;return}p.lit=true;p.n=1;lit.push(p);combo++;const v=(p.k==='s'?100:p.k==='v'?500:10)*(combo>14?3:combo>7?2:1);if(p.k==='v'){api.quip(turn?'up':'good');api.sfx('good')}score[turn]+=v;spark(p,p.k==='s'?14:p.k==='v'?22:6);if(p.k==='s'&&!suns()&&solo&&!slow){slow=1.6;api.sfx('good');api.stage.shake(8)}api.sfx('plink',Math.min(24,combo));pops.push({x:p.x,y:p.y,t:0,v});if(p.k==='p')power(p);hud()}
 const helper=solo?ch:foe?.id,PW=POWERS[helper]?helper:'';
 function power(p){const near=n=>pegs.filter(q=>!q.gone&&!q.lit&&q.k==='s').sort((a,b)=>(a.x-p.x)**2+(a.y-p.y)**2-(b.x-p.x)**2-(b.y-p.y)**2).slice(0,n);pops.push({x:p.x,y:p.y-14,t:-.3,v:POWERS[PW]?.[0]||'Pop'});api.sfx('coin');
  if(PW==='gale'&&ball)ball.vy=-760;else if(PW==='kevin'&&ball)for(const d of[-1,1])extra.push({...ball,vx:ball.vx*.6+d*170,vy:-260,t:0,still:0,lag:.35});else if(PW==='wattson')for(const q of near(2)){bolts.push({a:[p.x,p.y],b:[q.x,q.y],t:0});hit(q)}else if(PW==='orin')net=2;else if(PW==='moss'&&ball)ball.big=2.6;else for(const q of pegs)if(!q.gone&&!q.lit&&(q.x-p.x)**2+(q.y-p.y)**2<5800)hit(q)}
 // One violet peg per shot is worth a fortune.
 const shine=()=>{pegs.forEach(p=>{if(p.k==='v')p.k='b'});const c=pegs.filter(p=>!p.gone&&p.k==='b');if(c.length)api.pick(c).k='v'};
 function calc(){guide=[];const b=launch(aim),k=pegs.filter(p=>!p.gone);let h=false;for(let i=0;i<90&&!h;i++){step(b,k,()=>h=true);if(i%7===0)guide.push([b.x,b.y])}}
 const setAim=a=>{aim=Math.max(.12,Math.min(3.02,a));calc()};
 function fire(){if(ball||over||!alive)return;ball=launch(aim);combo=0;lit=[];extra=[];net=0;if(solo)balls--;else shots[turn]--;api.sfx('tap');note.textContent='';hud()}
 function landed(caught){ball=null;extra=[];lit.forEach(p=>p.gone=true);shine();if(!caught)api.quip(combo>11?(turn?'up':'good'):combo<2&&!turn?'bad':'');if(caught){if(solo){balls++;note.textContent='In the bucket. Ball back.'}else{score[turn]+=150;note.textContent='In the bucket, 150 extra.'}api.sfx('coin')}else note.textContent=combo?`${combo} pegs`:'Nothing. Impressive, really.';
  if(solo){if(!suns()){over=true;hud();return setTimeout(()=>alive&&api.finish({won:true,dew:75+balls*5,flag:'suns',line:`Every sun lit, with ${balls} balls to spare and ${score[0]} points.`}),700)}if(!balls){over=true;hud();return setTimeout(()=>alive&&api.finish({won:false,dew:10+(14-suns())*3,line:`${suns()} suns left. ${score[0]} points.`}),700)}}
  else{turn=1-turn;if(pegs.filter(p=>!p.gone).length<8){pegs=board();note.textContent+=' Fresh board.'}if(!shots[0]&&!shots[1]){over=true;const w=score[0]>score[1];hud();return setTimeout(()=>alive&&api.finish({won:w,dew:w?85:20,line:`${score[0]} to ${score[1]} against ${foe.name}.`}),800)}if(turn===1)think()}calc();hud()}
 function think(){let best=-1,ba=1.5;for(let i=0;i<3+foe.skill*14;i++){const a=api.rnd(.3,2.84),b=launch(a),s=new Set,k=pegs.filter(p=>!p.gone);for(let j=0;j<900&&b.y<H;j++)step(b,k,p=>s.add(p));let v=0;s.forEach(p=>v+=p.k==='s'?100:10);if(v>best){best=v;ba=a}}plan={a:ba+api.rnd(-.09,.09)*(1.05-foe.skill),t:0};note.textContent=`${foe.name} is lining one up.`}
 function draw(){x.setTransform(dpr,0,0,dpr,0,0);x.clearRect(0,0,W,H);if(net){x.fillStyle='#ff6a10';x.fillRect(0,H-6,W,6)}for(const b of bolts){x.globalAlpha=1-b.t;x.strokeStyle='#fff6a0';x.lineWidth=5;x.beginPath();x.moveTo(...b.a);for(let i=1;i<6;i++)x.lineTo(b.a[0]+(b.b[0]-b.a[0])*i/6+api.rnd(-14,14),b.a[1]+(b.b[1]-b.a[1])*i/6+api.rnd(-14,14));x.lineTo(...b.b);x.stroke();x.globalAlpha=1}
  if(!ball&&!over&&turn===0){x.fillStyle='#fff';guide.forEach(([a,b],i)=>{x.globalAlpha=.95-i*.05;x.beginPath();x.arc(a,b,3.5,0,7);x.fill()});x.globalAlpha=1}
  for(const p of pegs)if(!p.gone){put(x,p.lit?'l':p.k,p.x,p.y,p.lit?36:p.k==='s'?34:31)}
  for(const q of rings){x.globalAlpha=1-q.t;x.strokeStyle=q.c;x.lineWidth=4*(1-q.t)+1;x.beginPath();x.arc(q.x,q.y,14+q.t*26,0,7);x.stroke()}for(const q of sparks){x.globalAlpha=1-q.t;x.fillStyle=q.c;x.beginPath();x.arc(q.x,q.y,4.2*(1-q.t*.6),0,7);x.fill()}x.globalAlpha=1;
  x.save();x.translate(300,34);x.rotate(aim);put(x,'cannon',22,0,76,.6);x.restore();x.drawImage(turn?Buddy.img(foe,lit.length>6?'yay':''):mug[lit.length>6?1:0],264,-13,72,84);
  put(x,'bucket',buck,H-14,124,.44);
  for(const b of[ball,...extra])if(b){for(let i=0;i<(b.tr||[]).length;i++){x.globalAlpha=.08+.05*i;x.fillStyle='#fff';x.beginPath();x.arc(...b.tr[i],R*(.35+i*.09),0,7);x.fill()}x.globalAlpha=1;put(x,'ball',b.x,b.y,R*(b.big>0?4.4:2.3))}
  if(slow>0){x.textAlign='center';x.font='700 54px Hind,sans-serif';x.lineWidth=10;x.strokeStyle='#c85a00';x.fillStyle='#fff6b0';x.strokeText('Last sun!',300,330);x.fillText('Last sun!',300,330)}
  x.textAlign='center';x.font='800 18px "M PLUS Rounded 1c",sans-serif';for(const p of pops){x.globalAlpha=Math.max(0,1-p.t);x.fillStyle='#fff';x.strokeStyle='#064a80';x.lineWidth=4;x.strokeText(p.v,p.x,p.y-16-p.t*26);x.fillText(p.v,p.x,p.y-16-p.t*26)}x.globalAlpha=1}
 function loop(t){if(!alive)return;const d=Math.min(.05,(t-last)/1000||0);last=t;if(slow>0)slow-=d;acc+=slow>0?d*.22:d;sparks=sparks.filter(q=>{q.t+=d*1.7;q.vy+=420*d;q.x+=q.vx*d;q.y+=q.vy*d;return q.t<1});rings=rings.filter(q=>(q.t+=d*2.6)<1);pops=pops.filter(p=>(p.t+=d*1.4)<1);bolts=bolts.filter(b=>(b.t+=d*3)<1);for(const b of[ball,...extra])if(b)(b.tr||=[]).push([b.x,b.y])>7&&b.tr.shift();
  if(plan){plan.t+=d;aim+=(plan.a-aim)*Math.min(1,d*5);if(plan.t>1.3){aim=plan.a;plan=null;fire()}}
  while(acc>DT){acc-=DT;bt+=DT;buck=300+Math.sin(bt*1.1)*235;for(const p of pegs)if(p.mv)p.x=p.x0+Math.sin(bt*.9)*46*p.mv;for(const b of extra){if(b.lag>0){b.lag-=DT;continue}step(b,pegs,hit);if(b.y>H+20||b.t>9)b.dead=1}extra=extra.filter(b=>!b.dead);if(ball){if(ball.big>0)ball.big-=DT;if(net&&ball.y>H-14&&ball.vy>0){ball.vy=-Math.abs(ball.vy)*.86;net--;api.sfx('tap')}step(ball,pegs,hit);const slow=Math.hypot(ball.vx,ball.vy)<45;ball.still=slow?ball.still+DT:0;if(ball.still>.5||ball.t>14){lit.forEach(p=>p.gone=true);ball.still=0;ball.vy-=60;ball.vx+=40}if(ball.y>H-22&&Math.abs(ball.x-buck)<50)landed(true);else if(ball.y>H+20)landed(false)}}
  draw();requestAnimationFrame(loop)}
 const at=e=>{const r=cv.getBoundingClientRect(),px=(e.clientX-r.left)/r.width*W-300,py=(e.clientY-r.top)/r.height*H-34;if(!ball&&turn===0)setAim(Math.atan2(Math.max(py,4),px))};
 cv.onpointermove=at;cv.onpointerdown=e=>{at(e);cv.setPointerCapture(e.pointerId)};cv.onpointerup=e=>{if(turn===0){at(e);fire()}};
 cv.onkeydown=e=>{if(turn||ball)return;if(e.key==='ArrowLeft')setAim(aim+.03);else if(e.key==='ArrowRight')setAim(aim-.03);else if(e.key===' ')fire();else return;e.preventDefault()};
 shine();calc();hud();note.textContent='Point and click to fire. On a phone, drag to aim and let go.';cv.focus({preventScroll:true});requestAnimationFrame(loop);
 api.tools?.({'+5 balls':()=>{if(solo)balls+=5;else shots[0]+=5;hud()},'Leave one sun':()=>{let k=0;pegs.forEach(p=>{if(p.k==='s'&&!p.gone&&k++)p.gone=true});calc();hud()}});
 return()=>{alive=false}}});
}

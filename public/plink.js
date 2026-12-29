// Plinkadilly: aim, drop, light the pegs.
{
const W=600,H=640,R=9,PR=11,DT=1/120;
function board(){const p=[],add=(x,y)=>{if(x>28&&x<W-28&&!p.some(q=>(q.x-x)**2+(q.y-y)**2<900))p.push({x,y,k:'b'})},v=Math.random()*3|0;
 if(v===0)for(let r=0;r<7;r++)for(let c=0;c<10;c++)add(48+c*56+(r%2)*28,170+r*50+Math.sin(c*.8)*16);
 if(v===1){for(const[cx,cy]of[[160,260],[440,260],[300,430]])for(const[rad,n]of[[34,6],[78,13]])for(let i=0;i<n;i++)add(cx+Math.cos(i/n*6.283)*rad,cy+Math.sin(i/n*6.283)*rad);for(let i=0;i<5;i++){add(50+i*28,480+i*18);add(550-i*28,480+i*18)}for(let i=0;i<5;i++)add(300,160+i*36)}
 if(v===2)for(let r=0;r<6;r++)for(let i=0;i<13;i++)add(40+i*43,190+r*58+Math.sin(i*.55+r)*30);
 const s=[...p].sort(()=>Math.random()-.5);s.slice(0,14).forEach(q=>q.k='s');s.slice(14,16).forEach(q=>q.k='p');return p}
const launch=a=>({x:300+Math.cos(a)*44,y:34+Math.sin(a)*44,vx:Math.cos(a)*560,vy:Math.sin(a)*560,t:0,still:0});
// One physics step, shared by the real ball, the aim guide and the rival's planning.
function step(b,pegs,hit){b.t+=DT;b.vy+=620*DT;b.x+=b.vx*DT;b.y+=b.vy*DT;if(b.x<R){b.x=R;b.vx=Math.abs(b.vx)*.85}if(b.x>W-R){b.x=W-R;b.vx=-Math.abs(b.vx)*.85}if(b.y<R){b.y=R;b.vy=Math.abs(b.vy)*.8}
 for(const p of pegs){if(p.gone)continue;const dx=b.x-p.x,dy=b.y-p.y,d2=dx*dx+dy*dy;if(d2<(R+PR)**2){const d=Math.sqrt(d2)||1,nx=dx/d,ny=dy/d,v=b.vx*nx+b.vy*ny;b.x=p.x+nx*(R+PR);b.y=p.y+ny*(R+PR);if(v<0){b.vx-=1.78*v*nx;b.vy-=1.78*v*ny}hit(p)}}}
const COL={b:['#c9f1ff','#1d9be0','#0a5c98'],s:['#fff6b0','#ffb200','#b35f00'],p:['#eaffc4','#6cc628','#2f7d14'],l:['#fff','#ffe9f4','#ff5aa5']};
const spr={};function sprite(k){if(spr[k])return spr[k];const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),[a,b,d]=COL[k],g=x.createRadialGradient(24,20,2,32,32,25);g.addColorStop(0,a);g.addColorStop(.6,b);g.addColorStop(1,d);x.fillStyle=g;x.beginPath();x.arc(32,32,25,0,7);x.fill();x.strokeStyle='#fff';x.lineWidth=2.5;x.stroke();x.fillStyle='#ffffffb0';x.beginPath();x.ellipse(28,19,13,7,-.3,0,7);x.fill();return spr[k]=c}
Sky.register({id:'plink',name:'Plinkadilly',blurb:'One ball, sixty pegs, zero dignity.',about:'Aim, let go, and watch it bounce. Suns are worth the most, green pegs pop everything near them, and landing in the moving bucket gives the ball back.',
art:`<svg viewBox="0 0 300 140" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="pa" x2="0" y2="1"><stop stop-color="#ffe27a"/><stop offset="1" stop-color="#ff8a3c"/></linearGradient></defs><path fill="url(#pa)" d="M0 0h300v140H0z"/><path d="M40 20Q90 10 104 58T176 74 226 124" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="1 10" stroke-linecap="round"/>${[[104,76],[150,40],[176,96],[214,60],[60,100],[250,104],[132,122],[268,36],[34,54]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="13" fill="${i%3?'#1d9be0':'#ffcf33'}" stroke="#fff" stroke-width="2.5"/><ellipse cx="${x-2}" cy="${y-6}" rx="7" ry="4" fill="#fff" opacity=".75"/>`).join('')}<circle cx="226" cy="118" r="10" fill="#fff"/></svg>`,
modes:[{id:'pve',name:'Catch the suns',blurb:'Light all 14 suns with nine balls.'},{id:'pvp',name:'Shot for shot',blurb:'Share one board with a bot, five shots each. Highest score wins.'}],
start(el,mode,api){
 const solo=mode==='pve',foe=solo?null:api.bot();el.innerHTML=`<div class="plk"><canvas id="pk" tabindex="0" aria-label="Plinkadilly board. Left and right arrows aim, space fires."></canvas><div class="side"></div></div><p class="note" aria-live="polite"></p>`;
 const mug=['','yay'].map(m=>Buddy.img(api.me(),m));const cv=el.querySelector('canvas'),x=cv.getContext('2d'),side=el.querySelector('.side'),note=el.querySelector('.note'),dpr=Math.min(2,devicePixelRatio||1);cv.width=W*dpr;cv.height=H*dpr;
 let alive=true,pegs=board(),aim=1.57,ball=null,turn=0,balls=solo?9:5,shots=[5,5],score=[0,0],lit=[],combo=0,buck=300,bt=0,pops=[],last=0,acc=0,guide=[],plan=null,over=false;
 const suns=()=>pegs.filter(p=>p.k==='s'&&!p.gone&&!p.lit).length;
 const hud=()=>{side.innerHTML=solo?`<div class="box"><small>Balls left</small><div class="num">${balls}</div></div><div class="box"><small>Suns left</small><div class="num">${suns()}</div></div><div class="box"><small>Score</small><div class="num">${score[0]}</div></div>`:`<div class="box"><small>You, ${shots[0]} left</small><div class="num">${score[0]}</div></div><div class="box"><small>${api.esc(foe.name)}, ${shots[1]} left</small><div class="num">${score[1]}</div></div>`};
 function hit(p){if(p.lit){if(++p.n>14)p.gone=true;return}p.lit=true;p.n=1;lit.push(p);combo++;const v=(p.k==='s'?100:10)*(combo>14?3:combo>7?2:1);score[turn]+=v;api.sfx('plink',Math.min(24,combo));pops.push({x:p.x,y:p.y,t:0,v});if(p.k==='p')for(const q of pegs)if(!q.gone&&!q.lit&&(q.x-p.x)**2+(q.y-p.y)**2<5800)hit(q);hud()}
 function calc(){guide=[];const b=launch(aim),k=pegs.filter(p=>!p.gone);let h=false;for(let i=0;i<90&&!h;i++){step(b,k,()=>h=true);if(i%7===0)guide.push([b.x,b.y])}}
 const setAim=a=>{aim=Math.max(.12,Math.min(3.02,a));calc()};
 function fire(){if(ball||over||!alive)return;ball=launch(aim);combo=0;lit=[];if(solo)balls--;else shots[turn]--;api.sfx('tap');note.textContent='';hud()}
 function landed(caught){ball=null;lit.forEach(p=>p.gone=true);if(caught){if(solo){balls++;note.textContent='In the bucket. Ball back.'}else{score[turn]+=150;note.textContent='In the bucket, 150 extra.'}api.sfx('coin')}else note.textContent=combo?`${combo} pegs`:'Nothing. Impressive, really.';
  if(solo){if(!suns()){over=true;hud();return setTimeout(()=>alive&&api.finish({won:true,dew:75+balls*5,flag:'suns',line:`Every sun lit, with ${balls} balls to spare and ${score[0]} points.`}),700)}if(!balls){over=true;hud();return setTimeout(()=>alive&&api.finish({won:false,dew:10+(14-suns())*3,line:`${suns()} suns left. ${score[0]} points.`}),700)}}
  else{turn=1-turn;if(pegs.filter(p=>!p.gone).length<8){pegs=board();note.textContent+=' Fresh board.'}if(!shots[0]&&!shots[1]){over=true;const w=score[0]>score[1];hud();return setTimeout(()=>alive&&api.finish({won:w,dew:w?85:20,line:`${score[0]} to ${score[1]} against ${foe.name}.`}),800)}if(turn===1)think()}calc();hud()}
 function think(){let best=-1,ba=1.5;for(let i=0;i<9;i++){const a=api.rnd(.3,2.84),b=launch(a),s=new Set,k=pegs.filter(p=>!p.gone);for(let j=0;j<900&&b.y<H;j++)step(b,k,p=>s.add(p));let v=0;s.forEach(p=>v+=p.k==='s'?100:10);if(v>best){best=v;ba=a}}plan={a:ba+api.rnd(-.035,.035),t:0};note.textContent=`${foe.name} is lining one up.`}
 function draw(){x.setTransform(dpr,0,0,dpr,0,0);const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0b74c4');g.addColorStop(.6,'#5cc8f0');g.addColorStop(1,'#c9f6ff');x.fillStyle=g;x.fillRect(0,0,W,H);
  x.fillStyle='#ffffff22';for(const[a,b,r]of[[90,520,120],[480,150,90],[330,340,160]]){x.beginPath();x.arc(a,b,r,0,7);x.fill()}
  if(!ball&&!over&&turn===0){x.fillStyle='#fff';guide.forEach(([a,b],i)=>{x.globalAlpha=.95-i*.05;x.beginPath();x.arc(a,b,3.5,0,7);x.fill()});x.globalAlpha=1}
  for(const p of pegs)if(!p.gone){const s=p.lit?32:27;x.drawImage(sprite(p.lit?'l':p.k),p.x-s/2,p.y-s/2,s,s);if(p.k==='s'&&!p.lit){x.strokeStyle='#fff3a0';x.lineWidth=2;x.beginPath();x.arc(p.x,p.y,16,0,7);x.stroke()}}
  x.save();x.translate(300,34);x.rotate(aim);const c=x.createLinearGradient(0,-14,0,14);c.addColorStop(0,'#fff');c.addColorStop(.5,'#9bd4ee');c.addColorStop(1,'#3b86ad');x.fillStyle=c;x.beginPath();x.roundRect(0,-13,48,26,9);x.fill();x.restore();x.drawImage(turn?Buddy.img(foe):mug[lit.length>6?1:0],258,-12,84,93);
  const bg=x.createLinearGradient(0,H-26,0,H);bg.addColorStop(0,'#c5f08a');bg.addColorStop(1,'#3b8a10');x.fillStyle=bg;x.beginPath();x.roundRect(buck-52,H-24,104,40,12);x.fill();x.strokeStyle='#fff';x.lineWidth=3;x.stroke();
  if(ball){x.fillStyle='#fff';x.beginPath();x.arc(ball.x,ball.y,R,0,7);x.fill();x.strokeStyle='#0a5c98';x.lineWidth=1.5;x.stroke();x.fillStyle='#bfe6f7';x.beginPath();x.arc(ball.x+2,ball.y+3,4,0,7);x.fill()}
  x.textAlign='center';x.font='800 18px "M PLUS Rounded 1c",sans-serif';for(const p of pops){x.globalAlpha=Math.max(0,1-p.t);x.fillStyle='#fff';x.strokeStyle='#064a80';x.lineWidth=4;x.strokeText(p.v,p.x,p.y-16-p.t*26);x.fillText(p.v,p.x,p.y-16-p.t*26)}x.globalAlpha=1}
 function loop(t){if(!alive)return;const d=Math.min(.05,(t-last)/1000||0);last=t;acc+=d;pops=pops.filter(p=>(p.t+=d*1.4)<1);
  if(plan){plan.t+=d;aim+=(plan.a-aim)*Math.min(1,d*5);if(plan.t>1.3){aim=plan.a;plan=null;fire()}}
  while(acc>DT){acc-=DT;bt+=DT;buck=300+Math.sin(bt*1.1)*235;if(ball){step(ball,pegs,hit);const slow=Math.hypot(ball.vx,ball.vy)<45;ball.still=slow?ball.still+DT:0;if(ball.still>.5||ball.t>14){lit.forEach(p=>p.gone=true);ball.still=0;ball.vy-=60;ball.vx+=40}if(ball.y>H-22&&Math.abs(ball.x-buck)<50)landed(true);else if(ball.y>H+20)landed(false)}}
  draw();requestAnimationFrame(loop)}
 const at=e=>{const r=cv.getBoundingClientRect(),px=(e.clientX-r.left)/r.width*W-300,py=(e.clientY-r.top)/r.height*H-34;if(!ball&&turn===0)setAim(Math.atan2(Math.max(py,4),px))};
 cv.onpointermove=at;cv.onpointerdown=e=>{at(e);cv.setPointerCapture(e.pointerId)};cv.onpointerup=e=>{if(turn===0){at(e);fire()}};
 cv.onkeydown=e=>{if(turn||ball)return;if(e.key==='ArrowLeft')setAim(aim+.03);else if(e.key==='ArrowRight')setAim(aim-.03);else if(e.key===' ')fire();else return;e.preventDefault()};
 calc();hud();note.textContent='Point and click to fire. On a phone, drag to aim and let go.';cv.focus({preventScroll:true});requestAnimationFrame(loop);
 api.tools?.({'+5 balls':()=>{if(solo)balls+=5;else shots[0]+=5;hud()},'Leave one sun':()=>{let k=0;pegs.forEach(p=>{if(p.k==='s'&&!p.gone&&k++)p.gone=true});calc();hud()}});
 return()=>{alive=false}}});
}

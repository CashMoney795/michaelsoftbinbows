// The world behind everything: a rendered scene, a slow parallax, and one light canvas of drifting things.
{
const $=s=>document.querySelector(s),W=document.querySelectorAll('#sky .w'),cv=$('#air'),x=cv.getContext('2d'),P=n=>Buddy.pic('u/'+n),R=(a,b)=>a+Math.random()*(b-a);
const calm=matchMedia('(prefers-reduced-motion:reduce)');let on=0,now='',w=0,h=0,bits=[],kind='',last=0,mx=0,my=0,sx=0,sy=0,tick=0;
// [what, how many, size range, speed up/down, sideways, spin]
const K={bub:(n,a,b)=>({p:'bub',n,a,b,vy:-26,vx:6,wob:22}),snow:n=>({dot:'#fff',n,a:2,b:6,vy:46,vx:12,wob:26}),petal:(n,p='petal',a=12,b=26,vy=38)=>({p,n,a,b,vy,vx:26,wob:40,rot:1.4}),glow:(n,c)=>({glow:c,n,a:3,b:9,vy:-7,vx:9,wob:30,tw:1}),drift:(n,p,a,b,y0,y1,v=9)=>({p,n,a,b,vy:0,vx:v,wob:5,lane:[y0,y1]})};
const S={morning:[K.drift(3,'cloud',150,300,.02,.24,7),K.drift(1,'ship',60,90,.12,.3,11),K.bub(11,16,70)],sunset:[K.bub(9,16,60),K.glow(14,'255,220,140')],aurora:[K.glow(34,'150,255,215')],'th-meadow':[K.drift(2,'cloud',150,280,.02,.2,7),K.petal(16,'seed',14,30,15),K.bub(5,16,50)],'th-gum':[K.drift(2,'cloud',150,280,.02,.2,7),K.petal(18),K.bub(6,16,60)],'th-snow':[K.snow(70)],
'th-reef':[K.bub(20,8,46),{p:'../r/fish',n:5,a:30,b:64,vy:0,vx:-34,wob:12,lane:[.12,.6]}],'th-metro':[K.glow(30,'255,120,210'),K.glow(16,'120,235,255')],'th-space':[K.glow(40,'220,230,255'),{star:1,n:1,a:1,b:1,vy:220,vx:560,wob:0}],
'g-reel':[K.bub(14,8,46)],'g-spell':[K.petal(12,'plane',30,56,16)],'g-park':[K.drift(1,'ship',60,90,.08,.3,12)],'g-plink':[K.bub(7,14,46),K.petal(8,'seed',14,28,14)],'g-deep':[K.glow(38,'120,240,255'),K.bub(8,6,22)],'g-blob':[K.bub(14,12,60)],'g-bluff':[K.glow(30,'255,214,120')],'g-chess':[K.petal(12,'maple',14,28,26)]};
const make=(k,first)=>{const z=R(k.a,k.b),o={k,z,x:R(-.05,1.05)*w,y:k.lane?R(k.lane[0],k.lane[1])*h:first?R(-.1,1.1)*h:k.vy>0?-z*2:h+z,s:R(.65,1.35),f:R(0,6.3),r:R(0,6.3)};if(k.lane&&!first)o.x=k.vx>0?-z*1.5:w+z*1.5;return o};
function size(){w=innerWidth;h=innerHeight;const d=Math.min(1.5,devicePixelRatio||1);cv.width=w*d;cv.height=h*d;x.setTransform(d,0,0,d,0,0)}
function fill(){const small=w<700?.55:1;bits=(S[kind]||[]).flatMap(k=>Array.from({length:Math.max(1,Math.round(k.n*(k.lane?1:small)))},()=>make(k,true)))}
function draw(dt){x.clearRect(0,0,w,h);tick+=dt;for(let i=0;i<bits.length;i++){const o=bits[i],k=o.k;o.y+=k.vy*o.s*dt;o.x+=(k.vx*o.s+Math.cos(tick*.7*o.s+o.f)*k.wob*.6)*dt;const X=o.x-sx*(8+o.z*.35),Y=o.y+(k.lane?Math.sin(tick*.5+o.f)*5:0)-sy*(5+o.z*.2);
  if(k.star){if(o.y>h*1.2||o.x>w*1.6){if(Math.random()<dt*.18){o.x=R(-.2,.5)*w;o.y=R(-.1,.2)*h}else{o.y=h*1.3}}else{const g=x.createLinearGradient(X-120,Y-47,X,Y);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'#fff');x.strokeStyle=g;x.lineWidth=2.5;x.beginPath();x.moveTo(X-120,Y-47);x.lineTo(X,Y);x.stroke()}continue}
  if(k.dot){x.globalAlpha=.85;x.fillStyle=k.dot;x.beginPath();x.arc(X,Y,o.z/2,0,7);x.fill();x.globalAlpha=1}
  else if(k.glow){const a=.35+.65*Math.abs(Math.sin(tick*.9*o.s+o.f)),r=o.z*2.2;x.globalAlpha=a;x.drawImage(halo(k.glow),X-r,Y-r,r*2,r*2);x.globalAlpha=1}
  else{const m=P(k.p);if(m.complete&&m.naturalWidth){const H=o.z*m.naturalHeight/m.naturalWidth;if(k.rot){x.save();x.translate(X,Y);x.rotate(Math.sin(tick*k.rot*o.s*.6+o.f)*.9+(k.p==='plane'?0:o.r));x.drawImage(m,-o.z/2,-H/2,o.z,H);x.restore()}else x.drawImage(m,X-o.z/2,Y-H/2,o.z,H)}}
  if(o.y<-h*.14&&k.vy<0||o.y>h*1.1&&k.vy>0||o.x>w*1.25&&k.vx>0||o.x<-w*.25)bits[i]=make(k)}}
const hal={};function halo(c){if(hal[c])return hal[c];const e=document.createElement('canvas');e.width=e.height=48;const g=e.getContext('2d'),r=g.createRadialGradient(24,24,0,24,24,24);r.addColorStop(0,'#fff');r.addColorStop(.22,`rgba(${c},.95)`);r.addColorStop(1,`rgba(${c},0)`);g.fillStyle=r;g.fillRect(0,0,48,48);return hal[c]=e}
// Half the frame rate is plenty for scenery, and it leaves the time to the games.
function loop(t){requestAnimationFrame(loop);if(document.hidden)return;const gap=document.body.classList.contains('lite')?90:document.body.hasAttribute('data-play')?48:30;if(t-last<gap)return;const dt=Math.min(.12,(t-last)/1000);last=t;if(calm.matches)return;const ox=sx,oy=sy;sx+=(mx-sx)*.09;sy+=(my-sy)*.09;if(Math.abs(ox-sx)+Math.abs(oy-sy)>.0015)W[on].style.transform=`translate(${-sx*14}px,${-sy*9}px)`;if(!document.body.classList.contains('liter'))draw(dt);else if(bits.length){bits=[];x.clearRect(0,0,w,h)}}
addEventListener('pointermove',e=>{if(e.pointerType==='touch')return;mx=e.clientX/innerWidth*2-1;my=e.clientY/innerHeight*2-1},{passive:true});
let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(()=>{size();fill()},150)});
window.Air={scene(img,k){if(img===now)return;now=img;const url=Buddy.art(img),im=new Image,go=()=>{if(now!==img)return;const a=W[on],b=W[on^=1];b.style.backgroundImage=`url(${url})`;b.classList.add('on');a.classList.remove('on')};im.onload=im.onerror=go;im.src=url;if(k!==kind){kind=k;fill();if(calm.matches){x.clearRect(0,0,w,h)}}}};
size();requestAnimationFrame(loop);
}

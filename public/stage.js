// The stage: moving scenery behind each game, the two big characters beside it, and things that fly between them.
{
const $=s=>document.querySelector(s),calm=()=>matchMedia('(prefers-reduced-motion:reduce)').matches,still=()=>calm()||document.body.classList.contains('lite');
// [picture, where it stands, how it moves, extra timing]
const a=(n,css,cls='',live)=>`<img src="${Buddy.art('w/'+n+(live&&!still()?'-a':''))}" alt="" class="${cls}" style="${css}" draggable="false">`,x=(n,css,cls='')=>`<img src="${Buddy.art(n)}" alt="" class="${cls}" style="${css}" draggable="false">`;
const many=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('');
// Each place gets one or two moving things, low or to the side, and an empty middle.
const fig=(X,Y,k,dl,f='#111318')=>`<g transform="translate(${X} ${Y}) scale(${k})"><g class="jump" style="--dl:${dl}s"><path fill="${f}" d="M-38 0c-7-44 9-66 38-66s45 22 38 66z"/><circle fill="${f}" cy="-98" r="29"/></g></g>`;
const ring=(X,Y,R)=>R.map(([r,w,c],i)=>`<circle class="puls" style="--dl:-${i*.35}s;transform-origin:${X}px ${Y}px" cx="${X}" cy="${Y}" r="${r}" fill="none" stroke="${c}" stroke-width="${w}"/>`).join('');
// Frutiger Metro is flat ink on white: circles, one long flourish, and people dancing in silhouette.
const metro=()=>`<svg class="metro" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="11" cy="11" r="4.200" fill="#f0178c"/></pattern><radialGradient id="dm"><stop stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient><mask id="dk"><circle cx="1480" cy="150" r="330" fill="url(#dm)"/></mask></defs>
<g class="slow" style="transform-origin:180px 900px">${Array.from({length:18},(_,i)=>`<path d="M180 900L${180+2200*Math.cos(-i*.35)} ${900+2200*Math.sin(-i*.35)}L${180+2200*Math.cos(-i*.35-.17)} ${900+2200*Math.sin(-i*.35-.17)}z" fill="#eef1f4"/>`).join('')}</g>
<rect x="1150" y="-180" width="660" height="660" fill="url(#dots)" mask="url(#dk)"/>
${ring(180,900,[[232,10,'#111318'],[202,26,'#f0178c'],[166,6,'#111318'],[92,54,'#f0178c']])}${ring(1500,930,[[212,8,'#111318'],[182,26,'#f0178c'],[146,8,'#111318'],[84,48,'#111318']])}
<g fill="none" stroke-linecap="round"><path class="flow" d="M-40 620C180 380 330 760 210 800S60 640 240 560 420 690 360 740" stroke="#111318" stroke-width="13"/><path class="flow b" d="M-40 660C160 460 270 720 250 830" stroke="#f0178c" stroke-width="22"/><path class="flow" d="M1650 520C1450 330 1280 640 1400 720S1570 560 1420 500 1260 610 1310 680" stroke="#111318" stroke-width="13"/><path class="flow b" d="M1650 580C1480 430 1390 660 1420 800" stroke="#f0178c" stroke-width="22"/></g></svg>`;
const aurora=()=>`<svg class="auro" viewBox="0 0 1600 900" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="ag"><stop stop-color="#38d8ff" stop-opacity="0"/><stop offset=".5" stop-color="#7af0ff"/><stop offset="1" stop-color="#2a7aff" stop-opacity="0"/></linearGradient></defs><g fill="none" stroke="url(#ag)">${Array.from({length:15},(_,i)=>`<path d="M-100 ${560+i*7}C300 ${220+i*24} 620 ${880-i*13} 940 ${500+i*9}S1420 ${240+i*20} 1720 ${470+i*5}" stroke-width="${i%5===2?3:1.200}" opacity="${.18+.05*(i%5)}"/>`).join('')}</g></svg>`;
const SETS={
reel:()=>`<i class="rays"></i>${[[5,30,34,-6],[3.400,46,41,-24],[2.600,22,52,-37]].map(([w,t,d,l])=>x('r/fish',`width:${w}vw;top:${t}%;--t:${d}s;--dl:${l}s`,'cross')).join('')}`,
spell:metro,
park:()=>`<svg class="tech" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g fill="#f26a10">${Array.from({length:4},(_,i)=>`<path class="chev" style="--dl:${i*.18}s" d="M${1330+i*46} 792l24 26-24 26h17l24-26-24-26z"/>`).join('')}</g><g class="slow" style="transform-origin:150px 180px" fill="none" stroke="#c4ccd2"><circle cx="150" cy="180" r="96" stroke-width="2"/><circle cx="150" cy="180" r="78" stroke-width="12" stroke-dasharray="3 9.250"/><path d="M150 60v48M150 252v48M30 180h48M222 180h48" stroke="#f26a10" stroke-width="3"/></g></svg>`,
plink:()=>`${a('sun','width:19vw;right:4vw;top:3vh;--t:80s','turn')}<div class="mill" style="left:6vw;height:44vh">${a('mast','height:100%')}${a('rotor','--t:11s','turn')}</div>`,
deep:()=>`<div class="sink"><i class="surf" style="background-image:url(${Buddy.art('e/reel')})"></i>${aurora()}${[[9,38,13,0],[80,56,16,-2],[12,82,11,-3]].map(([l,t,w,d])=>a('jelly',`width:${w}vw;left:${l}%;top:${t}%;--dl:${d}s`,'bobs',1)).join('')}${many(18,i=>`<u style="left:${i*37%100}%;top:${40+i*3.200}%;--dl:-${i*.37}s"></u>`)}</div>`,
blob:()=>many(3,i=>x('u/bub',`width:${[9,5,7][i]}vw;left:${[7,20,84][i]}%;top:${[16,40,22][i]}%;--dl:-${i*1.700}s`,'bobs')),
bluff:()=>`<i class="beam" style="left:50%;--c:#ffd9a8"></i>`,
chess:()=>a('bough','width:34vw;right:-7vw;top:9%;transform-origin:100% 20%','sway l flip')};
const pos=e=>{e=typeof e==='string'?(e==='me'?$('#you svg'):e==='foe'?$('#quip svg'):$(e)):e;const r=e?.getBoundingClientRect?.();return r?.width?[r.left+r.width/2,r.top+r.height/2]:null};
let T=0;
window.Stage={
 set(id){const s=$('#set');s.className='on set-'+id;s.innerHTML=SETS[id]?.()||''},
 clear(){const s=$('#set');s.className='';s.innerHTML='';document.body.style.removeProperty('--dep')},
 depth(v){document.body.style.setProperty('--dep',Math.min(1,v))},
 // You, on the left. Mood fades back on its own.
 you(p,mood){const y=$('#you');if(!y)return;y.innerHTML=Buddy(p,mood,'class="bod"');clearTimeout(T);if(mood)T=setTimeout(()=>{if(y.isConnected)y.innerHTML=Buddy(p,'','class="bod"')},2600)},
 // Throw a picture (or a bit of text) from one place to another. Resolves when it lands.
 fly(what,from,to,{n=1,size=44,ms=620,arc=90,gap=70}={}){const A=pos(from),B=pos(to);if(!A||!B||calm())return Promise.resolve();
  return Promise.all(Array.from({length:n},(_,i)=>new Promise(done=>{const e=document.createElement('div');e.className='fly';if(/^[a-z]\/[\w-]+$/.test(what))e.innerHTML=x(what,`width:${size}px`);else{e.textContent=what[i%what.length]||what;e.classList.add('tx')}document.body.append(e);const j=()=>(Math.random()-.5)*50,mx=(A[0]+B[0])/2+j(),my=Math.min(A[1],B[1])-arc+j();
   e.animate([{transform:`translate(${A[0]}px,${A[1]}px) translate(-50%,-50%) scale(.4)`},{transform:`translate(${mx}px,${my}px) translate(-50%,-50%) scale(1.15) rotate(${j()*5}deg)`,offset:.5},{transform:`translate(${B[0]+j()*.5}px,${B[1]+j()*.5}px) translate(-50%,-50%) scale(.7) rotate(${j()*9}deg)`}],{duration:ms,delay:i*gap,easing:'cubic-bezier(.4,.1,.6,1)',fill:'both'}).onfinish=()=>{e.remove();done()}})))},
 hit(who,text,good){const p=pos(who),t=who==='me'?$('#you'):who==='foe'?$('#quip'):typeof who==='string'?$(who):null;if(t&&!calm())t.animate([{transform:'none'},{transform:'translateX(-12px) rotate(-4deg)'},{transform:'translateX(10px) rotate(3deg)'},{transform:'none'}],{duration:360});if(p&&text){const e=document.createElement('div');e.className='dmg'+(good?' up':'');e.textContent=text;e.style.cssText=`left:${p[0]}px;top:${p[1]-40}px`;document.body.append(e);setTimeout(()=>e.remove(),1100)}},
 shake(k=6){if(!calm())$('#arena')?.animate([{transform:'none'},{transform:`translate(${k}px,${-k/2}px)`},{transform:`translate(${-k}px,${k/2}px)`},{transform:`translate(${k/2}px,0)`},{transform:'none'}],{duration:320})}};
}

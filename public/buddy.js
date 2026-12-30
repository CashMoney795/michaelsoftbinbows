// Buddies: glass figures with no faces. Head and body are separate 3D renders on one canvas, so they move apart, and the fancy pieces are little animated pictures.
{
const V=3,art=n=>`art/${n}.webp?${V}`;
const FR='x="-10" y="-30" width="120" height="140"',lay=n=>`<image href="${art(n)}" ${FR}/>`;
const keys=t=>CATALOG.ITEMS.filter(i=>i.type===t).map(i=>i.key),FACES=keys('face'),HATS=keys('hat'),PROPS=keys('prop'),COLORS=keys('color'),MOVING=CATALOG.MOVING;
const BACK=['wings','cape','jetpack'],HANG=['balloon','lantern','plane','jelly','koi','dolphin'];
const calm=matchMedia('(prefers-reduced-motion:reduce)');
// Auras come in two halves, one behind the buddy and one in front.
const im=(n,x,y,w,h=w,c='',s='')=>`<image class="${c}" style="${s}" href="${art(n)}" x="${x-w/2}" y="${y-h/2}" width="${w}" height="${h}"/>`;
const AURAS={
petals:()=>[`<g class="spin">${Array.from({length:9},(_,i)=>`<g transform="rotate(${i*40} 50 48)">${im('u/petal',50,-10+i%3*7,11+i%2*4)}</g>`).join('')}</g>`,''],
notes:()=>['',[[6,36,16],[95,20,14],[92,66,18],[10,78,13]].map(([x,y,z],i)=>im('w/note',x,y,z,z*1.33,'up','animation-delay:-'+i*.7+'s')).join('')],
storm:()=>['',im('u/cloud',50,-16,60,32,'drft')+'<g class="rain" stroke="#8fdcff" stroke-width="2.4" stroke-linecap="round"><path d="M16 14l-3 10M6 34l-3 10M84 14l-3 10M96 34l-3 10M8 56l-3 10M94 60l-3 10"/></g>'],
sparkle:()=>['',[[4,30,17],[96,20,14],[8,76,13],[95,72,18],[20,-4,13],[84,-8,15]].map(([x,y,z],i)=>im('w/glint',x,y,z,z,'twk','animation-delay:-'+i*.4+'s')).join('')],
flame:()=>['<defs><radialGradient id="flz" cy=".8"><stop stop-color="#fff"/><stop offset=".4" stop-color="#7ae4ff"/><stop offset="1" stop-color="#1a7aff" stop-opacity=".15"/></radialGradient></defs><g class="flame"><path d="M50-26c7 24 42 34 46 76 3 38-18 62-46 62S1 88 4 50c2-18 13-24 15-40 7 6 10 11 11 20 9-18 16-32 20-56z" fill="url(#flz)" opacity=".85"/></g>',''],
bubbles:()=>[im('u/bub',10,-2,20,20,'up'),[[2,34,24],[98,48,20],[6,82,16],[96,88,26],[86,4,18]].map(([x,y,z],i)=>im('u/bub',x,y,z,z,'up','animation-delay:-'+i*.6+'s')).join('')],
sunburst:()=>[`<g class="spin">${im('w/sun',50,46,132)}</g>`,''],
orbit:()=>['<g class="spin"><circle cx="50" cy="48" r="55" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="40 10"/>'+im('u/globe',50,-8,17)+im('k/ball',50,103,9)+'</g>',''],
swoosh:()=>{const p=(d,c,w,o)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" opacity="${o}"/>`;return[`<g class="swsh">${p('M-6 88C22 116 84 70 104 26S70-26 44-20','#7ee0ff',9,.55)+p('M-8 78C24 104 80 62 98 26S72-20 48-16','#b8f04a',5,.8)+p('M-4 96C26 120 92 78 108 28','#fff',2.4,.95)}</g>`,`<g class="swsh b">${p('M104 70C78 108 26 104-4 74','#fff',2.2,.9)+p('M106 80C78 116 24 112-6 84','#5ad2ff',5,.5)}</g>`]},
aurora:()=>['<defs><radialGradient id="auz"><stop stop-color="#5ff0c0"/><stop offset="1" stop-color="#5ff0c0" stop-opacity="0"/></radialGradient><radialGradient id="auy"><stop stop-color="#a86bff"/><stop offset="1" stop-color="#a86bff" stop-opacity="0"/></radialGradient></defs><ellipse cx="50" cy="48" rx="68" ry="66" fill="url(#auz)"/><ellipse class="spin" cx="62" cy="48" rx="58" ry="44" fill="url(#auy)"/><ellipse class="spin" cx="40" cy="60" rx="46" ry="60" fill="url(#auy)"/>','']};
const DEF={color:'sky',face:'smile',hat:'none',prop:'none',aura:'none'};
const read=p=>{const L={...DEF,...(p.look||{})};return{color:COLORS.includes(L.color)?L.color:'sky',face:L.face!=='smile'&&FACES.includes(L.face)?L.face:'',hat:L.hat!=='none'&&HATS.includes(L.hat)?L.hat:'',prop:L.prop!=='none'&&PROPS.includes(L.prop)?L.prop:'',aura:L.aura}};
// p is anyone with a .look, or a .cast member. Mood is 'yay' or 'sad', and shows in how they stand.
// Big buddies (class "bod") get the moving pictures. Small ones, slow computers and reduced motion get the still ones.
function buddy(p,mood,extra=''){
 const live=/\bbod\b/.test(extra)&&!calm.matches&&!document.body.classList.contains('lite'),md=mood==='yay'||mood==='sad'?' md-'+mood:'';
 if(extra.includes('class="'))extra=extra.replace('class="',`class="bd3${md} `);else extra+=` class="bd3${md}"`;
 if(!/viewBox=/.test(extra))extra+=' viewBox="-10 -30 120 140"';
 const head=`<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" ${extra}>`,mv=`<g class="mv mv-${/^[a-z]+$/.test(p.move||'')?p.move:'bob'}">`;
 if(/^[a-z]{3,8}$/.test(p.cast||''))return head+mv+`<ellipse cx="50" cy="105" rx="32" ry="4.5" fill="#04263c" opacity=".22"/><g class="bc bc-${p.cast}">`+lay('b/z-'+p.cast+(md?'-'+mood:''))+'</g></g></svg>';
 const L=read(p),a=n=>live&&MOVING.includes(n)?'-a':'',c=L.color,fin=live&&MOVING.includes('c-'+c)?'-a':'',[ab,af]=AURAS[L.aura]?.()||['',''];
 const prop=L.prop?`<g class="bp${HANG.includes(L.prop)?' hang':''}">${lay('b/p-'+L.prop+a('p-'+L.prop))}</g>`:'',back=BACK.includes(L.prop);
 return head+ab+mv+'<ellipse cx="50" cy="105" rx="33" ry="4.5" fill="#04263c" opacity=".25"/>'+(back?prop:'')+`<g class="bt">${lay('b/t-'+c+(mood==='yay'?'-yay':fin))}</g><g class="bh">${lay('b/o-'+c+fin)}${L.face?lay('b/f-'+L.face+a('f-'+L.face)):''}${L.hat?lay('b/h-'+L.hat+a('h-'+L.hat)):''}</g>`+(back?'':prop)+'</g>'+af+'</svg>'}
// Pictures for the canvas games. They fill in as soon as they arrive.
const pics={};const pic=n=>pics[n]||=Object.assign(new Image,{src:art(n)});
const imgs={};
buddy.img=(p,mood)=>{const k=JSON.stringify([p.look,p.cast,mood]);if(!imgs[k]){const c=document.createElement('canvas');c.width=240;c.height=280;const x=c.getContext('2d'),L=read(p),b=BACK.includes(L.prop),pr=L.prop?['b/p-'+L.prop]:[],parts=(p.cast?['b/z-'+p.cast+(mood?'-'+mood:'')]:[...(b?pr:[]),'b/t-'+L.color+(mood==='yay'?'-yay':''),'b/o-'+L.color,...(L.face?['b/f-'+L.face]:[]),...(L.hat?['b/h-'+L.hat]:[]),...(b?[]:pr)]).map(pic);
 const paint=()=>{x.clearRect(0,0,240,280);parts.forEach(i=>i.complete&&i.naturalWidth&&x.drawImage(i,0,0,240,280))};parts.forEach(i=>i.complete?0:i.addEventListener('load',paint));paint();imgs[k]=c}return imgs[k]};
buddy.pic=pic;buddy.art=art;buddy.src=(n,c='')=>`<img src="${art(n)}" alt="" draggable="false" class="${c}">`;
window.Buddy=buddy;
}

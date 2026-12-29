// Reel Cousins: push-your-luck dice and cards. Original take on the 1994 card-and-dice party game idea.
{
const I={fish:'<path d="M4 20c6-12 20-13 27-2l6-7q-3 9 0 18l-6-7C24 33 10 32 4 20z" fill="#ff7a3c" stroke="#b63c0c" stroke-width="1.5"/><path d="M9 16c5-5 12-6 17-1-6-2-11-1-17 1z" fill="#fff" opacity=".6"/><circle cx="12" cy="19" r="2.2" fill="#3a1200"/>',
shell:'<path d="M20 5c12 0 17 12 15 19L24 33h-8L5 24C3 17 8 5 20 5z" fill="#ff9ec9" stroke="#b83878" stroke-width="1.5"/><path d="M20 7v25M12 10l5 22M28 10l-5 22M7 19l8 12M33 19l-8 12" stroke="#b83878" stroke-width="1.4"/>',
sun:'<path d="M20 2l4 7 8-3-1 8 8 3-7 5 4 7-8 1-1 8-7-4-7 4-1-8-8-1 4-7-7-5 8-3-1-8 8 3z" fill="#ffb800"/><circle cx="20" cy="20" r="9.5" fill="#ffe45c" stroke="#c77700" stroke-width="1.5"/><ellipse cx="18" cy="16" rx="5" ry="3" fill="#fff" opacity=".8"/>',
leaf:'<path d="M6 34C2 14 16 4 36 5c1 20-10 32-27 26z" fill="#6cc628" stroke="#2f7d14" stroke-width="1.5"/><path d="M6 35C12 24 20 16 30 11" fill="none" stroke="#2f7d14" stroke-width="2"/>',
wild:'<circle cx="20" cy="20" r="16" fill="#b9ecff" stroke="#0a7fc0" stroke-width="2"/><path d="M20 11l2.7 6 6.5.600-5 4.3 1.6 6.4-5.8-3.4-5.8 3.4 1.6-6.4-5-4.3 6.5-.600z" fill="#0a7fc0"/><ellipse cx="14" cy="10" rx="5" ry="3" fill="#fff"/>',
cloud:'<path d="M9 30a7 7 0 0 1 0-14 10 10 0 0 1 19-3 8 8 0 0 1 3 17z" fill="#b7c7d1" stroke="#6f8997" stroke-width="1.5"/>'};
const svg=k=>`<svg viewBox="0 0 40 40" role="img" aria-label="${k}">${I[k]}</svg>`;
const SY=['fish','shell','sun','leaf'],FACES=[...SY,'wild','cloud'],BIG=['x2','x2','x3','brolly','leak','leak'];
const draw=()=>{const r=Math.random(),n=r<.45?1:r<.83?2:3,s=Array.from({length:n},()=>SY[Math.random()*4|0]).sort();return{s,p:[0,1,3,6][n],u:n<3&&Math.random()<.16}};
const fits=(c,d)=>{const h={};d.forEach(x=>h[x]=(h[x]||0)+1);let w=h.wild||0;for(const k of SY){const n=c.s.filter(x=>x===k).length-(h[k]||0);if(n>0)w-=n}return w>=0};
const jack=d=>d[0]!=='cloud'&&d.every(x=>x===d[0]);
const sum=a=>a.reduce((n,c)=>n+c.p,0);
Sky.register({id:'reel',name:'Reel Cousins',blurb:'Roll, match, and stop before you bust.',about:'Roll three dice and take a card whose symbols you matched. Keep rolling to build a pot, but one miss and the pot is gone. Bank it to keep it.',
art:`<svg viewBox="0 0 300 140" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="ra" x2="0" y2="1"><stop stop-color="#5fd6f0"/><stop offset="1" stop-color="#0668a8"/></linearGradient></defs><path fill="url(#ra)" d="M0 0h300v140H0z"/>${['fish','wild','sun'].map((k,i)=>`<g transform="translate(${42+i*76} ${36+(i%2)*10}) rotate(${[-9,4,10][i]})"><rect width="64" height="72" rx="14" fill="#fff"/><g transform="translate(9 13) scale(1.15)">${I[k]}</g></g>`).join('')}</svg>`,
modes:[{id:'pve',name:'The cousins\' table',blurb:'You against Gil, Bubba and Doug. First to 15 points.'},{id:'pvp',name:'Head to head',blurb:'One bot, first to 20. A jackpot also swipes their best card.'}],
start(el,mode,api){
 const goal=mode==='pve'?15:20,ps=[{...api.me(),you:true}];
 if(mode==='pve')ps.push({name:'Gil',fish:18,at:5,dare:.1},{name:'Bubba',fish:140,at:3,dare:.05},{name:'Doug',fish:275,at:8,dare:.6});else ps.push({...api.bot(),at:6,dare:.3});
 ps.forEach(p=>{p.bank=[];p.brolly=0;p.extra=0});
 let alive=true,who=0,table=[draw(),draw(),draw()],dice=['wild','wild','wild'],big=null,pot=[],mul=1,phase='start',msg='Your turn. Roll, or add the Big Die if you are feeling brave.',shake=false,wait=ms=>new Promise(r=>setTimeout(r,ms));
 const pts=p=>sum(p.bank)+p.extra, worth=()=>sum(pot)*mul;
 function render(){if(!alive)return;const me=ps[who].you;
  el.innerHTML=`<div class="seats">${ps.map((p,i)=>`<div class="seat ${i===who?'on':''}">${api.buddy(p)}<div><b>${api.esc(p.name)}</b>${pts(p)} of ${goal}${p.brolly?`, ${p.brolly} umbrella${p.brolly>1?'s':''}`:''}<div class="bar"><i style="width:${Math.min(100,pts(p)/goal*100)}%"></i></div></div></div>`).join('')}</div>
  <div class="felt"><div class="cards">${table.map((c,i)=>{const ok=phase==='take'&&fits(c,dice);return `<button class="kard ${ok?'ok':''}" data-c="${i}" ${ok&&me?'':'disabled'} aria-label="Card: ${c.s.join(', ')}, ${c.p} points"><span class="sy">${c.s.map(svg).join('')}</span>${c.u?'<small>+ umbrella</small>':''}<span class="num">${c.p}</span></button>`}).join('')}</div>
  <div class="dice">${dice.map(d=>`<span class="die ${shake?'sh':''}">${svg(d)}</span>`).join('')}${big?`<span class="die big ${shake?'sh':''}">${{x2:'×2',x3:'×3',brolly:'<svg viewBox="0 0 40 40"><path d="M4 20a16 14 0 0 1 32 0q-4-4-8 0-4-4-8 0-4-4-8 0-4-4-8 0z" fill="#d92b2b"/><path d="M20 18v14q0 4 5 3" fill="none" stroke="#5a2c00" stroke-width="3"/></svg>',leak:'Leak'}[big]}</span>`:''}</div>
  <p class="say" aria-live="polite">${api.esc(msg)}</p>
  <div class="acts">${me&&phase==='start'?`<button class="gl green" data-a="roll">Roll</button><button class="gl gold" data-a="dare">Roll with the Big Die</button>`:''}${me&&phase==='push'?`<button class="gl green" data-a="roll">Roll again</button><button class="gl gold" data-a="bank">Bank ${worth()}</button>`:''}</div></div>
  <div class="pay"><span>Bubble with a star: matches anything</span><span>Cloud: matches nothing</span><span>Three of a kind: jackpot, take all three cards</span><span>Umbrella: saves one pot</span><span>Big Die: ×2, ×3, an umbrella, or a leak that loses your best card</span></div>`}
 async function roll(dare){phase='roll';shake=true;big=dare?'x2':null;for(let k=0;k<7;k++){dice=dice.map(()=>api.pick(FACES));if(dare)big=api.pick(BIG);api.sfx('roll');render();await wait(80);if(!alive)return}
  shake=false;const p=ps[who];msg='';
  if(dare){if(big==='x2')mul=2;if(big==='x3')mul=3;if(big==='brolly')p.brolly++;if(big==='leak'&&p.bank.length){p.bank.sort((a,b)=>b.p-a.p);const l=p.bank.shift();msg=`Leak! ${p.you?'You lose':p.name+' loses'} a ${l.p} point card. `}else if(big==='leak')msg='Leak, but there was nothing to lose. '}
  if(jack(dice)){pot.push(...table);p.brolly+=table.filter(c=>c.u).length;table=[draw(),draw(),draw()];msg+='Jackpot! All three cards.';if(mode==='pvp'){const o=ps[1-who];if(o.bank.length){o.bank.sort((a,b)=>b.p-a.p);const c=o.bank.shift();pot.push(c);msg+=` And ${o.you?'your':o.name+"'s"} best card, worth ${c.p}.`}}api.sfx('good');phase='push';render();return true}
  if(table.some(c=>fits(c,dice))){phase='take';msg+=p.you?'Match! Pick a card.':`${p.name} has a match.`;render();return true}
  api.sfx('bad');
  if(p.brolly&&pot.length){p.brolly--;msg+=`Miss, but the umbrella saves ${worth()} points.`;settle()}else{msg+=pot.length?`Miss. ${p.you?'Your':p.name+"'s"} ${worth()} point pot is gone.`:'Miss.';pot=[]}
  phase='end';render();await wait(1700);if(alive)next();return false}
 function take(i){const c=table[i];pot.push(c);if(c.u)ps[who].brolly++;table[i]=draw();api.sfx('plink',pot.length*2);phase='push';msg=`${worth()} in the pot${mul>1?` at ×${mul}`:''}. ${ps[who].you?'Push it?':''}`;render()}
 function settle(){const p=ps[who];p.bank.push(...pot);p.extra+=sum(pot)*(mul-1);pot=[]}
 async function bank(){const p=ps[who],w=worth();settle();api.sfx('coin');msg=`${p.you?'You bank':p.name+' banks'} ${w}.`;phase='end';render();await wait(1100);if(alive)next()}
 function next(){const p=ps[who];if(pts(p)>=goal){const y=pts(ps[0]);render();return api.finish({won:!!p.you,dew:p.you?(mode==='pve'?70:85):12+y,line:p.you?`You got to ${y} points first.`:`${p.name} got there first. You had ${y}.`})}
  who=(who+1)%ps.length;pot=[];mul=1;big=null;phase='start';msg=ps[who].you?'Your turn.':`${ps[who].name} is up.`;render();if(!ps[who].you)ai()}
 async function ai(){const p=ps[who];await wait(900);let first=true;while(alive){if(!await roll(first&&Math.random()<p.dare)||!alive)return;first=false;await wait(850);if(!alive)return;if(phase==='take'){const o=table.map((c,i)=>[fits(c,dice)?c.p+(c.u?1:0):-1,i]).sort((a,b)=>b[0]-a[0]);take(o[0][1]);await wait(850);if(!alive)return}if(worth()>=p.at||pts(p)+worth()>=goal)return bank()}}
 el.onclick=e=>{const b=e.target.closest('button');if(!b||!ps[who].you||b.disabled)return;if(b.dataset.c)take(+b.dataset.c);else if(b.dataset.a==='roll')roll(false);else if(b.dataset.a==='dare')roll(true);else if(b.dataset.a==='bank')bank()};
 api.tools?.({'+5 points':()=>{ps[0].extra+=5;render()},'+1 umbrella':()=>{ps[0].brolly++;render()}});
 render();return()=>{alive=false}}});
}

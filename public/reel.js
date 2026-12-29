// Reel Cousins: push-your-luck dice and cards. Original take on the 1994 card-and-dice party game idea.
{
const NAME={fish:'fish',shell:'shell',sun:'sun',leaf:'leaf',wild:'star bubble, matches anything',cloud:'storm cloud, matches nothing',brolly:'umbrella'};
const svg=k=>`<img src="${Buddy.art('r/'+k)}" alt="${NAME[k]}" draggable="false">`;
const SY=['fish','shell','sun','leaf'],FACES=[...SY,'wild','cloud'],BIG=['x2','x2','x3','brolly','leak','leak'];
const draw=()=>{const r=Math.random(),n=r<.45?1:r<.83?2:3,s=Array.from({length:n},()=>SY[Math.random()*4|0]).sort();return{s,p:[0,1,3,6][n],u:n<3&&Math.random()<.16}};
const fits=(c,d)=>{const h={};d.forEach(x=>h[x]=(h[x]||0)+1);let w=h.wild||0;for(const k of SY){const n=c.s.filter(x=>x===k).length-(h[k]||0);if(n>0)w-=n}return w>=0};
const jack=d=>d[0]!=='cloud'&&d.every(x=>x===d[0]);
// Pick one charm before you sit down.
const CHARMS=[{id:'brolly',n:'Spare umbrella',d:'Start with one umbrella.'},{id:'net',n:'Golden net',d:'Cards with three symbols are worth 2 more to you.'},{id:'calm',n:'Fair weather',d:'Your first roll each turn never shows a storm cloud.'},{id:'wind',n:'Second wind',d:'Once a game, a miss still banks half the pot.'},{id:'map',n:'Treasure map',d:'Start with 2 points.'}];
// Every fifth turn the sea does something.
const TIDES=[{n:'High tide',d:'Every card taken this turn is worth 1 more.',plus:1},{n:'Glassy water',d:'No storm clouds this turn.',calm:true},{n:'Pearl rush',d:'Banking this turn adds 2 points.',bank:2}];
const sum=a=>a.reduce((n,c)=>n+c.p,0);
Sky.register({id:'reel',name:'Reel Cousins',blurb:'Roll, match, and stop before you bust.',about:'Roll three dice and take a card whose symbols you matched. Keep rolling to build a pot, but one miss and the pot is gone. Bank it to keep it.',
modes:[{id:'pve',name:'The cousins\' table',blurb:'You against Gil, Bubba and Doug. First to 15 points.'},{id:'pvp',rival:true,ask:'Who is sitting down?',name:'Challenge a rival',blurb:'First to 20. A jackpot also swipes their best card.'}],
start(el,mode,api){
 const goal=mode==='pve'?15:20,ps=[{...api.me(),you:true}];
 if(mode==='pve')ps.push({name:'Gil',cast:'gil',at:5,dare:.1},{name:'Bubba',cast:'bubba',at:3,dare:.05},{name:'Doug',cast:'doug',at:8,dare:.6});else{const f=api.bot();ps.push({...f,at:Math.round(2+f.skill*6),dare:.12+f.skill*.3,sharp:f.skill})}
 ps.forEach(p=>{p.bank=[];p.brolly=0;p.extra=0});
 let shown=[],alive=true,who=0,table=[draw(),draw(),draw()],dice=['wild','wild','wild'],big=null,pot=[],mul=1,phase='charm',charm=null,tide=null,turns=0,wind=false,msg='Your turn. Roll, or add the Big Die if you are feeling brave.',shake=false,wait=ms=>new Promise(r=>setTimeout(r,ms));
 const cost=c=>c.p+(ps[who].you&&charm==='net'&&c.s.length===3?2:0)+(tide?.plus||0);
 const pts=p=>sum(p.bank)+p.extra, worth=()=>sum(pot)*mul;
 const offer=[...CHARMS].sort(()=>Math.random()-.5).slice(0,3);
 function render(){if(!alive)return;const me=ps[who].you;if(phase==='charm'){el.innerHTML=`<div class="felt charms"><h2>Pick a charm for the table</h2><div class="three">${offer.map(c=>`<button class="mode" data-charm="${c.id}"><b>${c.n}</b><span>${c.d}</span></button>`).join('')}</div></div>`;return}
  el.innerHTML=`<div class="seats">${ps.map((p,i)=>`<div class="seat ${i===who?'on':''}">${api.buddy(p)}<div><b>${api.esc(p.name)}</b>${pts(p)} of ${goal}${p.brolly?`, ${p.brolly} umbrella${p.brolly>1?'s':''}`:''}<div class="bar"><i style="width:${Math.min(100,pts(p)/goal*100)}%"></i></div></div></div>`).join('')}</div>
  <div class="felt">${tide?`<p class="tide"><b>${tide.n}.</b> ${tide.d}</p>`:''}<div class="cards">${table.map((c,i)=>{const ok=phase==='take'&&fits(c,dice);return `<button class="kard ${ok?'ok':''} ${shown.includes(c)?'':'new'}" data-c="${i}" ${ok&&me?'':'disabled'} aria-label="Card: ${c.s.join(', ')}, ${c.p} points"><span class="sy">${c.s.map(svg).join('')}</span>${c.u?'<small>+ umbrella</small>':''}<span class="num">${phase==='take'?cost(c):c.p}</span></button>`}).join('')}</div>
  <div class="dice">${dice.map(d=>`<span class="die ${shake?'sh':''}">${svg(d)}</span>`).join('')}${big?`<span class="die big ${shake?'sh':''}">${{x2:'×2',x3:'×3',brolly:svg('brolly'),leak:'Leak'}[big]}</span>`:''}</div>
  ${pot.length?`<div class="pot" aria-label="${worth()} points in the pot"><span class="num">${worth()}</span>${pot.map((c,i)=>`<i style="--k:${i-(pot.length-1)/2}">${svg(c.s[0]||'wild')}</i>`).join('')}</div>`:'<div class="pot none"><span>The pot is empty</span></div>'}
  <p class="say" aria-live="polite">${api.esc(msg)}</p>
  <div class="acts">${me&&phase==='start'?`<button class="gl green" data-a="roll">Roll</button><button class="gl gold" data-a="dare">Roll with the Big Die</button>`:''}${me&&phase==='push'?`<button class="gl green" data-a="roll">Roll again</button><button class="gl gold" data-a="bank">Bank ${worth()}</button>`:''}</div></div>
  <div class="pay"><span>${svg('wild')}Matches anything</span><span>${svg('cloud')}Matches nothing</span><span>Three of a kind: jackpot, take all three cards</span><span>${svg('brolly')}Saves one pot</span><span>Big Die: ×2, ×3, an umbrella, or a leak that loses your best card</span></div>`;shown=[...table]}
 async function roll(dare){const calm=tide?.calm||(ps[who].you&&charm==='calm'&&!pot.length),F=calm?FACES.filter(f=>f!=='cloud'):FACES;phase='roll';shake=true;big=dare?'x2':null;for(let k=0;k<7;k++){dice=dice.map(()=>api.pick(F));if(dare)big=api.pick(BIG);api.sfx('roll');render();await wait(80);if(!alive)return}
  shake=false;const p=ps[who];msg='';
  if(dare){if(big==='x2')mul=2;if(big==='x3')mul=3;if(big==='brolly')p.brolly++;if(big==='leak'&&p.bank.length){p.bank.sort((a,b)=>b.p-a.p);const l=p.bank.shift();msg=`Leak! ${p.you?'You lose':p.name+' loses'} a ${l.p} point card. `}else if(big==='leak')msg='Leak, but there was nothing to lose. '}
  if(jack(dice)){pot.push(...table);p.brolly+=table.filter(c=>c.u).length;table=[draw(),draw(),draw()];msg+='Jackpot! All three cards.';if(mode==='pvp'){const o=ps[1-who];if(o.bank.length){o.bank.sort((a,b)=>b.p-a.p);const c=o.bank.shift();pot.push(c);msg+=` And ${o.you?'your':o.name+"'s"} best card, worth ${c.p}.`}}api.sfx('good');api.quip(p.you?'good':'up');phase='push';render();return true}
  if(table.some(c=>fits(c,dice))){phase='take';msg+=p.you?'Match! Pick a card.':`${p.name} has a match.`;render();return true}
  api.sfx('bad');api.stage.shake(pot.length?9:4);
  if(p.brolly&&pot.length){p.brolly--;msg+=`Miss, but the umbrella saves ${worth()} points.`;settle()}else if(p.you&&charm==='wind'&&!wind&&worth()>1){wind=true;const h=worth()/2|0;p.extra+=h;pot=[];msg+=`Miss, but your second wind saves ${h}.`}else{if(p.you&&worth()>3)api.quip('bad');msg+=pot.length?`Miss. ${p.you?'Your':p.name+"'s"} ${worth()} point pot is gone.`:'Miss.';pot=[]}
  phase='end';render();await wait(1700);if(alive)next();return false}
 function take(i){if(ps[who].you||mode==='pvp')api.stage.fly('r/'+(table[i].s[0]||'wild'),el.querySelectorAll('.kard')[i],el.querySelector('.pot'),{size:54,ms:420});const c={...table[i],p:cost(table[i])};pot.push(c);if(c.u)ps[who].brolly++;table[i]=draw();api.sfx('plink',pot.length*2);phase='push';msg=`${worth()} in the pot${mul>1?` at ×${mul}`:''}. ${ps[who].you?'Push it?':''}`;render()}
 function settle(){const p=ps[who];p.bank.push(...pot);p.extra+=sum(pot)*(mul-1);pot=[]}
 async function bank(){const p=ps[who],w=worth()+(tide?.bank||0);api.stage.fly('r/sun',el.querySelector('.pot'),el.querySelector('.seat.on'),{n:Math.min(9,w),size:38});settle();p.extra+=tide?.bank||0;if(w>=7)api.quip(p.you?'good':'up');api.sfx('coin');msg=`${p.you?'You bank':p.name+' banks'} ${w}.`;phase='end';render();await wait(1100);if(alive)next()}
 function next(){const p=ps[who];if(pts(p)>=goal){const y=pts(ps[0]);render();return api.finish({won:!!p.you,dew:p.you?(mode==='pve'?70:85):12+y,line:p.you?`You got to ${y} points first.`:`${p.name} got there first. You had ${y}.`})}
  who=(who+1)%ps.length;pot=[];mul=1;big=null;phase='start';tide=++turns%5===4?api.pick(TIDES):null;msg=ps[who].you?'Your turn.':`${ps[who].name} is up.`;render();if(!ps[who].you)ai()}
 async function ai(){const p=ps[who];await wait(900);let first=true;while(alive){if(!await roll(first&&Math.random()<p.dare)||!alive)return;first=false;await wait(850);if(!alive)return;if(phase==='take'){const o=table.map((c,i)=>[fits(c,dice)?c.p+(c.u?1:0):-1,i]).filter(x=>x[0]>=0).sort((a,b)=>b[0]-a[0]);take((Math.random()<(p.sharp??.8)+.2?o[0]:api.pick(o))[1]);await wait(850);if(!alive)return}if(worth()>=p.at||pts(p)+worth()>=goal)return bank()}}
 el.onclick=e=>{const b=e.target.closest('button');if(!b||!ps[who].you||b.disabled)return;if(b.dataset.charm){charm=b.dataset.charm;if(charm==='brolly')ps[0].brolly++;if(charm==='map')ps[0].extra+=2;phase='start';api.sfx('coin');return render()}if(b.dataset.c)take(+b.dataset.c);else if(b.dataset.a==='roll')roll(false);else if(b.dataset.a==='dare')roll(true);else if(b.dataset.a==='bank')bank()};
 api.tools?.({'+5 points':()=>{ps[0].extra+=5;render()},'+1 umbrella':()=>{ps[0].brolly++;render()}});
 render();return()=>{alive=false}}});
}

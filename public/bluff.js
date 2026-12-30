// Bluffoon: poker hands with house guests who bend the scoring.
{
const SU=['drop','leaf','sun','heart'],SC=['#0572c4','#2f8a14','#b86800','#c92a4b'],RN=['2','3','4','5','6','7','8','9','10','J','Q','K','A'];
const SG=['<path d="M10 1c5 6 7 9 7 12a7 7 0 0 1-14 0c0-3 2-6 7-12z"/>','<path d="M2 18C1 7 8 1 18 2c1 10-5 17-13 14z"/>','<circle cx="10" cy="10" r="5"/><path d="M10 0v4M10 16v4M0 10h4M16 10h4M3 3l3 3M14 14l3 3M17 3l-3 3M6 14l-3 3" stroke="currentColor" stroke-width="2.4"/>','<path d="M10 18C2 12 0 8 2 4s7-3 8 1c1-4 6-5 8-1s0 8-8 14z"/>'];
const HT=[['High card',10,1],['Pair',15,2],['Two pair',25,2],['Three of a kind',30,3],['Straight',40,4],['Flush',45,4],['Full house',50,5],['Four of a kind',70,7],['Straight flush',110,9]];
const val=r=>r===12?11:r>8?10:r+2;
function rate(cs){const n={};cs.forEach(c=>(n[c.r]??=[]).push(c));const g=Object.values(n).sort((a,b)=>b.length-a.length||b[0].r-a[0].r),rs=[...new Set(cs.map(c=>c.r))].sort((a,b)=>a-b),fl=cs.length===5&&cs.every(c=>c.s===cs[0].s),st=rs.length===5&&(rs[4]-rs[0]===4||rs.join()==='0,1,2,3,12');
 if(st&&fl)return[8,cs];if(g[0]?.length===4)return[7,g[0]];if(g[0]?.length===3&&g[1]?.length===2)return[6,cs];if(fl)return[5,cs];if(st)return[4,cs];if(g[0]?.length===3)return[3,g[0]];if(g[0]?.length===2&&g[1]?.length===2)return[2,[...g[0],...g[1]]];if(g[0]?.length===2)return[1,g[0]];return[0,cs.length?[cs.reduce((a,b)=>b.r>a.r?b:a)]:[]]}
// Guests: chips add first, then +mult, then ×mult, in the order they sit.
const G=[
{n:'Mild Gary',l:{color:'mint',hat:'cap'},c:3,d:'+4 mult',f:x=>{x.m+=4}},
{n:'Twins',l:{color:'bubblegum',face:'starry'},c:4,d:'+8 mult if you play a pair or better',f:x=>{if([1,2,3,6,7].includes(x.t))x.m+=8}},
{n:'Lifeguard',l:{color:'sky',hat:'snorkel'},c:4,d:'Each drop card scores +12 chips',f:x=>{x.c+=12*x.s.filter(c=>c.s===0).length}},
{n:'Gardener',l:{color:'lime',hat:'sprout'},c:4,d:'Each leaf card scores +3 mult',f:x=>{x.m+=3*x.s.filter(c=>c.s===1).length}},
{n:'Tan Line',l:{color:'sunny',face:'shades'},c:4,d:'Each sun card scores +3 mult',f:x=>{x.m+=3*x.s.filter(c=>c.s===2).length}},
{n:'Sweetheart',l:{color:'cherry',prop:'balloon'},c:4,d:'Each heart card scores +12 chips',f:x=>{x.c+=12*x.s.filter(c=>c.s===3).length}},
{n:'Short Stack',l:{color:'tangerine',face:'sleepy'},c:5,d:'×2 if you play three cards or fewer',f:x=>{if(x.n<=3)x.m*=2}},
{n:'The Ruler',l:{color:'grape',hat:'halo'},c:6,d:'×3 if you play a straight',f:x=>{if(x.t===4||x.t===8)x.m*=3}},
{n:'Laundry Day',l:{color:'sky',prop:'cape'},c:6,d:'×2 if you play a flush',f:x=>{if(x.t===5||x.t===8)x.m*=2}},
{n:'Big Finish',l:{color:'gold',face:'smug'},c:6,d:'×3 on your last hand of the round',f:x=>{if(x.last)x.m*=3}},
{n:'Royal Pain',l:{color:'grape',hat:'crown'},c:5,d:'Each J, Q or K scores +15 chips',f:x=>{x.c+=15*x.s.filter(c=>c.r>8&&c.r<12).length}},
{n:'Hoarder',l:{color:'chrome',prop:'fishbowl'},c:5,d:'+1 mult for every tip you hold, up to 12',f:x=>{x.m+=Math.min(12,x.tips)}},
{n:'Patience',l:{color:'mint',prop:'scarf'},c:5,d:'+5 mult for each discard you have left',f:x=>{x.m+=5*x.disc}},
{n:'DJ Remainder',l:{color:'tangerine',hat:'phones'},c:7,d:'×1.5, always',f:x=>{x.m*=1.5}},
// The rivals drop by too, and they are worth the seat.
{n:'Dewey',l:{cast:'dewey'},c:4,d:'+30 chips. Just happy to be here',f:x=>{x.c+=30}},
{n:'Kevin',l:{cast:'kevin'},c:5,d:'×2 on your first hand, once he loads',f:x=>{if(x.first)x.m*=2}},
{n:'Gale',l:{cast:'gale'},c:5,d:'+3 mult for every card you play',f:x=>{x.m+=3*x.n}},
{n:'Wattson',l:{cast:'wattson'},c:6,d:'×2 if every card you play is the same color family',f:x=>{const r=new Set(x.cs.map(c=>c.s===0||c.s===1));if(x.n>2&&r.size===1)x.m*=2}},
{n:'CD-Rhonda',l:{cast:'rhonda'},c:7,d:'×2 on full houses and four of a kind, +6 mult otherwise',f:x=>{if([6,7].includes(x.t))x.m*=2;else x.m+=6}},
{n:'OR-1N',l:{cast:'orin'},c:6,d:'Each 2 to 9 card scores +10 chips',f:x=>{x.c+=10*x.s.filter(c=>c.r<8).length}},
{n:'Abyssa',l:{cast:'abyssa'},c:6,d:'×2 when you have no discards left',f:x=>{if(!x.disc)x.m*=2}},
{n:'Granny Moss',l:{cast:'moss'},c:7,d:'+2 mult for every round you have survived',f:x=>{x.m+=2*(x.round||0)}}];
const guest=g=>g.l.cast?{cast:g.l.cast}:{look:g.l};
const RULES=[['Hearts are shy','Heart cards score no chips.',(c)=>c.s===3],['Low tide','Drop cards score no chips.',c=>c.s===0],['No royals','J, Q and K score no chips.',c=>c.r>8&&c.r<12]];
function score(cs,guests,o={}){const[t,s]=rate(cs),lv=o.lv?.[t]||0,x={t,s,n:cs.length,c:HT[t][1]+lv*15,m:HT[t][2]+lv*2,last:o.last,first:o.first,round:o.round||0,cs,tips:o.tips||0,disc:o.disc||0};s.forEach(c=>{if(!o.rule||!o.rule(c))x.c+=val(c.r)});guests.forEach(g=>g.f(x));x.m=Math.round(x.m*10)/10;return{t,c:x.c,m:x.m,v:Math.round(x.c*x.m)}}
function best(h,gs,o){let b=null;for(let m=1;m<1<<h.length;m++){const cs=h.filter((_,i)=>m>>i&1);if(cs.length>5)continue;const r=score(cs,gs,o);if(!b||r.v>b.v)b={...r,cs}}return b}
const deck=()=>{const d=[];for(let s=0;s<4;s++)for(let r=0;r<13;r++)d.push({s,r,id:s*13+r});for(let i=51;i;i--){const j=Math.random()*(i+1)|0;[d[i],d[j]]=[d[j],d[i]]}return d};
// The rivals are the court: jack, queen, king and ace.
const COURT={9:'kevin',10:'rhonda',11:'moss',12:'abyssa'};
const card=(c,on,nw)=>`<button class="pc ${on?'on':''} ${nw?'new':''}" data-p="${c.id}" aria-pressed="${on}" aria-label="${RN[c.r]} of ${SU[c.s]}s" style="color:${SC[c.s]}"><b>${RN[c.r]}</b><svg viewBox="0 0 20 20" fill="currentColor">${SG[c.s]}</svg>${COURT[c.r]?`<img src="${Buddy.art('b/z-'+COURT[c.r])}" alt="">`:''}</button>`;
const NEED=[150,380,850,1700,3400,6200];
Sky.register({id:'bluff',name:'Bluffoon',blurb:'Poker hands, terrible guests, huge numbers.',about:'Play poker hands to score chips times mult. Between rounds, spend your tips on guests who sit at your table and bend the scoring in your favor.',
modes:[{id:'pve',name:'Six-round run',blurb:'Beat six rising targets. Rounds 3 and 6 come with a house rule.'},{id:'late',name:'The late show',blurb:'No final round. Targets keep climbing until you miss one. Eight rounds or more is a win.'},{id:'pvp',rival:true,ask:'Who is across the table?',name:'Head to head',blurb:'Three hands each, higher total takes the round, first to two.'}],
start(el,mode,api){const vs=mode==='pvp',late=mode==='late',need=r=>r<6?NEED[r]:Math.round(6200*1.75**(r-5)/50)*50,foe=vs?api.bot():null;let seen=new Set,alive=true,round=0,tips=vs?6:5,gs=[],fg=[],lv={},w=[0,0],D,hand,sel,hands,disc,tot,msg,ft,offer,byRank=true,busy=false,timer=0;
 const rule=()=>!vs&&round%3===2?RULES[((round/3|0)+rseed)%3]:null,rseed=Math.random()*3|0,opts=()=>({lv,tips,disc,last:hands===1,first:hands===(vs?3:4),round,rule:rule()?.[2]});
 function deal(){D=deck();hand=D.splice(0,8);sel=new Set;hands=vs?3:4;disc=3;tot=0;ft=0;msg='Pick up to five cards.';if(vs){const fd=deck();let h=fd.splice(0,8);for(let i=0;i<3;i++){if(i&&rate(h)[0]<1)h=fd.splice(0,8);const b=best(h,fg,{last:i===2,first:!i});ft+=Math.round(b.v*api.rnd(.3+foe.skill*.5,.62+foe.skill*.5));h=h.filter(c=>!b.cs.includes(c));h.push(...fd.splice(0,8-h.length))}}render()}
 const seats=()=>`<div class="guests">${[0,1,2,3,4].map(i=>gs[i]?`<div class="gst">${api.buddy(guest(gs[i]))}<b>${gs[i].n}</b><small>${gs[i].d}</small></div>`:'<div class="gst no"><small>Empty seat</small></div>').join('')}</div>`;
 function render(){if(!alive)return;const cs=hand.filter(c=>sel.has(c.id)),p=cs.length?score(cs,gs,opts()):null,srt=[...hand].sort((a,b)=>byRank?b.r-a.r||a.s-b.s:a.s-b.s||b.r-a.r),r=rule();
  el.innerHTML=`<div class="bf"><div class="bfh"><div class="box">${vs?`<small>Round ${round+1}. You ${w[0]}, ${api.esc(foe.name)} ${w[1]}</small>`:`<small>Round ${round+1}${late?'':' of 6'}${r?'. '+r[0]:''}</small>`}<div class="num">${tot.toLocaleString()}${vs?'':` / ${need(round).toLocaleString()}`}</div>${vs?'<small>Your total</small>':`<div class="bar" style="--b:#c22a5a"><i style="width:${Math.min(100,tot/need(round)*100)}%"></i></div>`}${r?`<small>${r[1]}</small>`:''}</div>
  <div class="box calcb"><small>${p?HT[p.t][0]:'No cards picked'}</small><div class="num"><span class="cp">${p?p.c:0}</span> × <span class="mt">${p?p.m:0}</span></div></div><div class="box"><small>Hands <b>${hands}</b>, discards <b>${disc}</b></small><div class="num">${tips} tips</div></div></div>${seats()}
  <div class="felt2"><p class="say" aria-live="polite">${api.esc(msg)}</p><div class="hand">${srt.map(c=>card(c,sel.has(c.id),!seen.has(c.id))).join('')}</div><div class="acts"><button class="gl green" data-a="play" ${!cs.length||busy?'disabled':''}>Play hand</button><button class="gl pale" data-a="disc" ${!cs.length||!disc||busy?'disabled':''}>Discard</button><button class="gl pale" data-a="sort">Sort by ${byRank?'suit':'rank'}</button></div></div></div>`;seen=new Set(hand.map(c=>c.id))}
 const refill=()=>{hand=hand.filter(c=>!sel.has(c.id));sel.clear();hand.push(...D.splice(0,8-hand.length))};
 function play(){const cs=hand.filter(c=>sel.has(c.id)),r=score(cs,gs,opts());tot+=r.v;hands--;api.stage.fly('w/glint','.hand .on','.bfh .box',{n:Math.min(10,3+r.t*2),size:36}).then(()=>alive&&api.stage.hit('.bfh .box','+'+r.v.toLocaleString(),true));if(r.t>3)api.stage.shake(6);msg=`${HT[r.t][0]}: ${r.c} × ${r.m} is ${r.v.toLocaleString()}.`;api.sfx('plink',r.t*2);api.quip(r.t>3?'good':r.t<1?'bad':'');refill();if(!vs&&tot>=need(round)||!hands){busy=true;render();timer=setTimeout(()=>{busy=false;if(alive)settle()},1300);return}render()}
 function settle(){if(vs){const y=tot>=ft;w[y?0:1]++;api.quip(y?'good':'up');const s=`You ${tot.toLocaleString()}, ${foe.name} ${ft.toLocaleString()}.`;if(w[0]===2||w[1]===2)return api.finish({won:w[0]===2,dew:w[0]===2?85:20,line:`${s} Final score ${w[0]} to ${w[1]}.`});fg.push(api.pick(G));tips+=5;return shop(`${y?'You take the round':foe.name+' takes the round'}. ${s}`)}
  if(tot<need(round))return api.finish({won:late&&round>7,dew:10+Math.min(late?90:45,round*9),line:late?`The curtain fell in round ${round+1}. You needed ${need(round).toLocaleString()} and scored ${tot.toLocaleString()}.`:`You needed ${need(round).toLocaleString()} and scored ${tot.toLocaleString()} in round ${round+1}.`});
  if(round===5&&!late)return api.finish({won:true,dew:110,flag:'bluff',line:`All six rounds cleared, the last with ${tot.toLocaleString()}.`});const got=4+hands+Math.min(4,tips/5|0);tips+=got;shop(`Round cleared. ${got} tips for the table.`)}
 function roll(){offer=G.filter(g=>!gs.includes(g)).sort(()=>Math.random()-.5).slice(0,3)}
 function shop(m){api.sfx('coin');roll();msg=m;up=[1,2,3,4,5,6].sort(()=>Math.random()-.5)[0];draw()}let up=1;
 function draw(){el.innerHTML=`<div class="bf"><div class="panel"><h2>Guest list</h2><p>${api.esc(msg)} You have <b>${tips} tips</b>.</p></div><div class="offer">${offer.map((g,i)=>`<div class="item bd"><div class="pv">${api.buddy(guest(g))}</div><b>${g.n}</b><small>${g.d}</small><button class="gl" data-g="${i}" ${tips<g.c||gs.length>4?'disabled':''}>${gs.length>4?'Table full':g.c+' tips'}</button></div>`).join('')}<div class="item"><div class="pv num">Lv ${(lv[up]||0)+2}</div><b>Rehearse: ${HT[up][0]}</b><small>+15 chips and +2 mult for this hand, all run</small><button class="gl" data-a="up" ${tips<4?'disabled':''}>4 tips</button></div></div>${seats()}<div class="acts" style="justify-content:center">${gs.map((g,i)=>`<button class="gl pale" data-k="${i}">Dismiss ${g.n}, +2</button>`).join('')}<button class="gl pale" data-a="re" ${tips<2?'disabled':''}>New guests, 2 tips</button><button class="gl green" data-a="next">Next round</button></div></div>`}
 el.onclick=e=>{const b=e.target.closest('button');if(!b||b.disabled||busy)return;const d=b.dataset;if(d.p){const i=+d.p;if(sel.has(i))sel.delete(i);else if(sel.size<5)sel.add(i);api.sfx('tap');render();el.querySelector(`[data-p="${i}"]`)?.focus({preventScroll:true})}
  else if(d.a==='play')play();else if(d.a==='disc'){disc--;msg='Fresh cards.';api.sfx('roll');refill();render()}else if(d.a==='sort'){byRank=!byRank;render()}
  else if(d.g){const g=offer[+d.g];tips-=g.c;gs.push(g);offer.splice(+d.g,1);api.sfx('coin');draw()}else if(d.k){gs.splice(+d.k,1);tips+=2;draw()}else if(d.a==='up'){tips-=4;lv[up]=(lv[up]||0)+1;api.sfx('coin');draw()}else if(d.a==='re'){tips-=2;roll();draw()}else if(d.a==='next'){round++;deal()}};
 api.tools?.({'+20 tips':()=>{tips+=20;el.querySelector('.offer')?draw():render()},'Pick my best hand':()=>{if(el.querySelector('.offer')||busy)return;sel=new Set(best(hand,gs,opts()).cs.map(c=>c.id));render()},...(vs?{}:{'One hand from winning':()=>{if(el.querySelector('.offer')||busy)return;tot=need(round)-1;render()}})});
 if(vs)shop('Pick a guest to start.'),round=-1;else deal();return()=>{alive=false;clearTimeout(timer)}}});
window.BLUFF_TEST={rate,best,score,G,NEED,deck,HT};
}

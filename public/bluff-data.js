// Bluffoon's rules: hands, guests, stickers, cue cards, critics. No drawing in here, so tests and balance runs can use it.
(root=>{
const SU=['drop','leaf','sun','heart'],RN=['2','3','4','5','6','7','8','9','10','J','Q','K','A'];
// [name, chips, mult, chips per level, mult per level]
const HT=[['High card',5,1,10,1],['Pair',10,2,15,1],['Two pair',20,2,20,1],['Three of a kind',30,3,20,2],['Straight',30,4,30,2],['Flush',35,4,20,2],['Full house',40,4,25,2],['Four of a kind',60,7,30,3],['Straight flush',100,8,40,4],['Five of a kind',120,12,40,4]];
const val=r=>r===12?11:r>8?10:r+2;
const isS=(c,s)=>c.s===s||c.e==='wild';
function rate(cs){const n={};cs.forEach(c=>(n[c.r]??=[]).push(c));const g=Object.values(n).sort((a,b)=>b.length-a.length||b[0].r-a[0].r),rs=[...new Set(cs.map(c=>c.r))].sort((a,b)=>a-b),fl=cs.length===5&&[0,1,2,3].some(s=>cs.every(c=>isS(c,s))),st=rs.length===5&&(rs[4]-rs[0]===4||rs.join()==='0,1,2,3,12'),k=g[0]?.length||0;
 if(k>=5)return[9,cs];if(st&&fl)return[8,cs];if(k===4)return[7,g[0]];if(k===3&&g[1]?.length===2)return[6,cs];if(fl)return[5,cs];if(st)return[4,cs];if(k===3)return[3,g[0]];if(k===2&&g[1]?.length===2)return[2,[...g[0],...g[1]]];if(k===2)return[1,g[0]];return[0,cs.length?[cs.reduce((a,b)=>b.r>a.r?b:a)]:[]]}
// Stickers go on cards and stay there for the whole run.
const STICK={gold:['Gilded','+30 chips when it scores'],velvet:['Velvet','+5 mult when it scores'],glass:['Glass','×2 mult when it scores. One time in four it shatters'],echo:['Echo','Scores twice'],wild:['Wildflower','Counts as every suit'],tip:['Tipped','Pays 1 tip when it scores'],anchor:['Anchor','×1.5 mult while it stays in your hand']};
/* Guests sit left to right and act in that order, so +mult belongs to the left of ×mult.
   card: for each card that scores. held: for each card left in hand. hand: once at the end. again: extra times a card scores.
   v is a number the guest remembers; grow changes it. */
const pct=(x,m)=>x.times(m);
const G=[
['gary','Mild Gary',3,1,'+4 mult',{hand:x=>x.mult(4)},{color:'mint',hat:'cap'}],
['twins','Twins',4,1,'+8 mult if your hand has a pair in it',{hand:x=>{if([1,2,3,6,7,9].includes(x.t))x.mult(8)}},{color:'bubblegum',face:'starry'}],
['guard','Lifeguard',4,1,'Drop cards score +15 chips',{card:(x,c)=>{if(isS(c,0))x.chips(15)}},{color:'sky',hat:'snorkel'}],
['garden','Gardener',4,1,'Leaf cards score +3 mult',{card:(x,c)=>{if(isS(c,1))x.mult(3)}},{color:'lime',hat:'sprout'}],
['tan','Tan Line',4,1,'Sun cards score +3 mult',{card:(x,c)=>{if(isS(c,2))x.mult(3)}},{color:'sunny',face:'shades'}],
['sweet','Sweetheart',4,1,'Heart cards score +15 chips',{card:(x,c)=>{if(isS(c,3))x.chips(15)}},{color:'cherry',prop:'balloon'}],
['short','Short Stack',5,2,'×2 mult if you play three cards or fewer',{hand:x=>{if(x.n<=3)pct(x,2)}},{color:'tangerine',face:'sleepy'}],
['ruler','The Ruler',6,2,'×3 mult on a straight',{hand:x=>{if(x.t===4||x.t===8)pct(x,3)}},{color:'grape',hat:'halo'}],
['laundry','Laundry Day',6,2,'×2.5 mult on a flush',{hand:x=>{if(x.t===5||x.t===8)pct(x,2.5)}},{color:'sky',prop:'cape'}],
['finish','Big Finish',6,2,'×3 mult on your last hand of the scene',{hand:x=>{if(x.last)pct(x,3)}},{color:'gold',face:'smug'}],
['royal','Royal Pain',5,1,'J, Q and K score +20 chips and +1 mult',{card:(x,c)=>{if(c.r>8&&c.r<12){x.chips(20);x.mult(1)}}},{color:'grape',hat:'crown'}],
['hoard','Hoarder',5,1,'+1 mult for each tip you hold, up to 15',{hand:x=>x.mult(Math.min(15,x.tips))},{color:'chrome',prop:'fishbowl'}],
['patience','Patience',5,1,'+5 mult for each discard you have left',{hand:x=>x.mult(5*x.disc)},{color:'mint',prop:'scarf'}],
['dj','DJ Remainder',7,2,'×1.5 mult, always',{hand:x=>pct(x,1.5)},{color:'tangerine',hat:'phones'}],
['dewey','Dewey',4,1,'+35 chips. Just happy to be here',{hand:x=>x.chips(35)},'dewey'],
['kevin','Kevin',5,2,'×2 mult on your first hand, once he loads',{hand:x=>{if(x.first)pct(x,2)}},'kevin'],
['gale','Gale',5,1,'+3 mult for each card you play',{hand:x=>x.mult(3*x.n)},'gale'],
['watt','Wattson',6,2,'×2 mult if you hold no cards of one of the suits',{hand:x=>{const all=[...x.held,...x.cs];if([0,1,2,3].some(s=>!all.some(c=>c.s===s)))pct(x,2)}},'wattson'],
['rhonda','CD-Rhonda',7,3,'×2.5 mult on a full house or better, +6 mult otherwise',{hand:x=>x.t>5?pct(x,2.5):x.mult(6)},'rhonda'],
['orin','OR-1N',6,1,'Cards from 2 to 9 score +12 chips',{card:(x,c)=>{if(c.r<8)x.chips(12)}},'orin'],
['abyssa','Abyssa',6,2,'×2 mult when you have no discards left',{hand:x=>{if(!x.disc)pct(x,2)}},'abyssa'],
['moss','Granny Moss',7,2,'+2 mult for every scene you have cleared',{hand:x=>x.mult(2*x.round)},'moss'],
// People who change how you build
['copy','Photocopier',8,3,'Does whatever the guest to the right does',{copy:true},{color:'chrome',hat:'headset'}],
['under','Understudy',6,2,'The first card to score goes twice more',{again:(x,c,i)=>i===0?2:0},{color:'mint',face:'starry',hat:'party'}],
['encore','One More Time',7,3,'On your last hand, every card scores again',{again:x=>x.last?1:0},{color:'gold',hat:'party'}],
['even','Even Steven',4,1,'2, 4, 6, 8 and 10 score +4 mult',{card:(x,c)=>{if([0,2,4,6,8].includes(c.r))x.mult(4)}},{color:'sky',face:'wink'}],
['odd','Odd Todd',4,1,'A, 3, 5, 7 and 9 score +25 chips',{card:(x,c)=>{if([12,1,3,5,7].includes(c.r))x.chips(25)}},{color:'tangerine',face:'wink'}],
['door','Doorman',7,3,'Each king left in your hand gives ×1.4 mult',{held:(x,c)=>{if(c.r===11)pct(x,1.4)}},{color:'cherry',hat:'cap'}],
['usher','Usher',5,1,'+2 chips for every card left in the deck',{hand:x=>x.chips(2*x.left)},{color:'grape',hat:'cap'}],
['flash','Flash Mob',7,3,'×2 mult if you play five cards and all five score',{hand:x=>{if(x.n===5&&x.s.length===5)pct(x,2)}},{color:'bubblegum',prop:'boombox'}],
['wall','Wallflower',6,2,'×4 mult if you play a single card',{hand:x=>{if(x.n===1)pct(x,4)}},{color:'lime',prop:'flower'}],
['mini','The Minimalist',6,2,'×0.6 more mult for each empty seat, counting their own',{hand:x=>pct(x,1+.6*(x.seats-x.guests+1))},{color:'chrome',face:'shades'}],
['collect','The Collector',7,3,'×0.08 more mult for every stickered card you own',{hand:x=>pct(x,1+.08*x.stuck)},{color:'grape',face:'shades'}],
// People who grow
['snow','Snowball',5,2,'Gains 4 chips for every card you discard',{hand:(x,g)=>x.chips(g.v),grow:(k,g,n)=>{if(k==='disc')g.v+=4*n}},{color:'sky',hat:'party'},0,g=>`+${g.v} chips`],
['flame','Old Flame',6,2,'Gains 1 mult for every heart that scores',{card:(x,c,g)=>{if(isS(c,3))x.grow(g,1)},hand:(x,g)=>x.mult(g.v)},{color:'cherry',face:'hearts'},0,g=>`+${g.v} mult`],
['method','Method Actor',7,3,'×0.2 more mult each time in a row you play the same kind of hand',{hand:(x,g)=>pct(x,x.t===x.prev?g.v+.2:1),grow:(k,g,x)=>{if(k==='played')g.v=x.t===x.prev?+(g.v+.2).toFixed(2):1}},{color:'tangerine',face:'smug'},1,g=>`×${g.v.toFixed(1)}`],
['ladder','Social Climber',6,2,'Gains 3 mult every time you clear a critic, 1 for any other scene',{hand:(x,g)=>x.mult(g.v),grow:(k,g,x)=>{if(k==='clear')g.v+=x?3:1}},{color:'sunny',hat:'crown'},2,g=>`+${g.v} mult`],
['ghost','The Ghostwriter',7,3,'Gains ×0.25 whenever a card leaves your deck for good',{hand:(x,g)=>pct(x,g.v),grow:(k,g,n)=>{if(k==='gone')g.v+=.25*n}},{color:'jelly',hat:'halo'},1,g=>`×${g.v.toFixed(2)}`],
// People who help backstage
['land','Landlord',6,2,'Pays 4 tips at the end of every scene',{pay:()=>4},{color:'gold',prop:'scarf'}],
['pick','Pickpocket',4,1,'Pays 1 tip for every hand you did not need',{pay:r=>r.hands},{color:'mint',face:'smug'}],
['tell','Fortune Teller',6,2,'Hands you a cue card at the start of every scene',{start:'cue'},{color:'grape',prop:'fishbowl'}],
['nephew','The Critic\'s Nephew',8,3,'Critics\' rules do not apply',{hush:true},{color:'sunny',face:'sleepy'}],
['stunt','Stunt Double',5,2,'If you miss a target but reach half of it, takes the fall for you, once',{save:true},{color:'tangerine',hat:'propeller'}]
].map(([id,n,c,r,d,h,l,v0,tag])=>({id,n,c,r,d,h,l:typeof l==='string'?{cast:l}:l,v0:v0||0,tag}));
const byId=Object.fromEntries(G.map(g=>[g.id,g]));
const seat=id=>({id,v:byId[id].v0});
// Cue cards: small one-off effects, mostly on cards you have picked.
const CUES={
gild:['Gold paint',2,'Gild up to 2 cards',c=>c.e='gold'],velvet:['Velvet rope',2,'Make up to 2 cards velvet',c=>c.e='velvet'],glass:['Looking glass',1,'Turn 1 card to glass',c=>c.e='glass'],echo:['Echo chamber',1,'Give 1 card an echo',c=>c.e='echo'],wild:['Seed packet',3,'Turn up to 3 cards into wildflowers',c=>c.e='wild'],tip:['Tip line',2,'Put tips on up to 2 cards',c=>c.e='tip'],anchor:['Anchor',1,'Anchor 1 card',c=>c.e='anchor'],
grow:['Growth spurt',3,'Up to 3 cards go up one rank',c=>c.r=Math.min(12,c.r+1)],drops:['Blue costume',3,'Up to 3 cards become drops',c=>c.s=0],leaves:['Green costume',3,'Up to 3 cards become leaves',c=>c.s=1],suns:['Gold costume',3,'Up to 3 cards become suns',c=>c.s=2],hearts:['Red costume',3,'Up to 3 cards become hearts',c=>c.s=3],
vanish:['Vanishing act',2,'Up to 2 cards leave your deck for good','gone'],double:['Body double',1,'Copy 1 card into your deck','copy'],pay:['Payday',0,'Doubles your tips, up to 15 more','pay'],notes:['Director\'s notes',0,'Your most played hand goes up a level','level']};
// Things for the theatre that last the whole run.
const PROPS={chair:['Extra chair','One more seat for a guest',12],curtain:['Slower curtain','One more hand every scene',11],bin:['Second wastebasket','One more discard every scene',9],sleeves:['Bigger sleeves','Hold nine cards',11],jar:['Bigger tip jar','Savings can earn up to 8 tips a scene',8],table:['Prop table','Hold one more cue card',7],coupon:['Regulars','Guests cost 2 tips less',9],script:['Clean script','Rehearsals go up two levels',10]};
// Critics close every act. [name, what they do, effect]
const CRITICS=[
{id:'heart',n:'Hearts are shy',d:'Heart cards do not score.',off:c=>c.s===3},{id:'drop',n:'Low tide',d:'Drop cards do not score.',off:c=>c.s===0},{id:'sun',n:'Overcast',d:'Sun cards do not score.',off:c=>c.s===2},{id:'leaf',n:'Hay fever',d:'Leaf cards do not score.',off:c=>c.s===1},{id:'royal',n:'No royals',d:'J, Q and K do not score.',off:c=>c.r>8&&c.r<12},
{id:'five',n:'Full cast only',d:'Only five-card hands score.',five:true},{id:'once',n:'Seen it before',d:'The same kind of hand only scores once.',once:true},{id:'heckle',n:'The heckler',d:'Two random cards leave your hand after every hand you play.',heckle:true},{id:'nodisc',n:'No rewrites',d:'No discards.',nodisc:true},{id:'cold',n:'Cold house',d:'Every hand starts with half its chips and mult.',cold:true},{id:'tax',n:'Ticket tax',d:'Every card you play costs a tip, while you have them.',tax:true}];
const TROUPES={house:['The house deck','All 52 cards, nothing up your sleeve.','gary',0],second:['Second drafts','One more discard every scene.','patience',1],money:['Old money','Start with 12 more tips.','hoard',2],court:['Royal court','No cards below 5. Straights are hard, royals are everywhere.','royal',3],duo:['Two tone','Only drops and hearts, two of each card.','sweet',4],odd:['Open mic','Start with a Photocopier and Dewey. One hand fewer.','copy',5]};
const LEVELS=[['Matinee','The friendly crowd.',1],['Evening','Targets are a quarter higher.',1.25],['Gala','Higher again, and one discard fewer.',1.5],['Opening night','Double targets, and a critic in every second scene too.',2]];
const BASE=[300,900,2400,6000];
const target=(act,sc,lvl=0,crit)=>{const b=act<4?BASE[act]:6000*2.6**(act-3)*(1+.12*(act-3));return Math.round(b*[1,1.5,2][sc]*LEVELS[lvl][2]*(crit?.half?.5:1)/10)*10};
/* Score a hand. Returns the total and the list of steps, so the page can play them one by one. */
function score(cs,seats,o={}){const[t,s0]=rate(cs),lv=o.lv?.[t]||0,crit=seats.some(g=>byId[g.id].h.hush)?null:o.critic,order=cs.filter(c=>s0.includes(c)),live=order.filter(c=>!(crit?.off?.(c))),held=o.held||[],steps=[],grown=new Map;
 let chips=HT[t][1]+HT[t][3]*lv,mult=HT[t][2]+HT[t][4]*lv,tips=0;if(crit?.cold){chips=Math.ceil(chips/2);mult=Math.max(1,Math.ceil(mult/2))}const base=[chips,mult];
 let who=null,card=null;const push=x=>steps.push({...x,who,card,c:chips,m:mult});
 const x={t,s:live,cs,n:cs.length,held,first:!!o.first,last:!!o.last,round:o.round||0,tips:o.tips||0,disc:o.disc||0,left:o.left??44,prev:o.prev??-1,seats:o.seats||5,guests:seats.length,stuck:o.stuck||0,
  chips(n){if(n){chips+=n;push({k:'c',n})}},mult(n){if(n){mult+=n;push({k:'m',n})}},times(n){if(n!==1){mult*=n;push({k:'x',n})}},grow(g,n){grown.set(g,(grown.get(g)||0)+n);g.v+=n}};
 const eff=seats.map((g,i)=>{let j=i;while(byId[seats[j]?.id]?.h.copy)j++;return seats[j]?{h:byId[seats[j].id].h,g:seats[j],i}:null}).filter(Boolean);
 live.forEach((c,i)=>{let times=1+(c.e==='echo'?1:0);for(const e of eff)times+=e.h.again?.(x,c,i)||0;for(let k=0;k<times;k++){card=c;who=null;x.chips(val(c.r));if(c.e==='gold')x.chips(30);if(c.e==='velvet')x.mult(5);if(c.e==='glass')x.times(2);if(c.e==='tip'){tips++;push({k:'t',n:1})}for(const e of eff)if(e.h.card){who=e.i;e.h.card(x,c,e.g)}}});
 for(const c of held){card=c;who=null;if(c.e==='anchor')x.times(1.5);for(const e of eff)if(e.h.held){who=e.i;e.h.held(x,c,e.g)}}
 card=null;for(const e of eff)if(e.h.hand){who=e.i;e.h.hand(x,e.g)}
 if(!o.real)for(const[g,n]of grown)g.v-=n;
 mult=Math.round(mult*100)/100;return{t,base,steps,scored:live,c:chips,m:mult,v:Math.round(chips*mult),tips,x}}
const combos=(h,max=5)=>{const out=[];for(let m=1;m<1<<h.length;m++){let n=0;for(let k=m;k;k&=k-1)n++;if(n<=max)out.push(h.filter((_,i)=>m>>i&1))}return out};
function best(h,seats,o={}){let b=null;for(const cs of combos(h)){if(o.critic?.five&&cs.length<5)continue;if(o.ban?.includes(rate(cs)[0]))continue;const r=score(cs,seats,{...o,held:h.filter(c=>!cs.includes(c))});if(!b||r.v>b.v)b={...r,cs}}return b}
const deck=(tr='house')=>{const d=[];let id=0;if(tr==='duo')for(let k=0;k<2;k++)for(const s of[0,3])for(let r=0;r<13;r++)d.push({s,r,id:id++,e:''});else for(let s=0;s<4;s++)for(let r=tr==='court'?3:0;r<13;r++)d.push({s,r,id:id++,e:''});return d};
const mix=(a,rnd=Math.random)=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=rnd()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
const X={SU,RN,HT,G,byId,seat,STICK,CUES,PROPS,CRITICS,TROUPES,LEVELS,target,rate,score,best,deck,mix,val,isS};
if(typeof module!=='undefined'&&module.exports)module.exports=X;else root.BLUFF=X;
})(globalThis);

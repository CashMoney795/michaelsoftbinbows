// Deep Cuts: the answer database, how answers are matched and priced, and how every dive is put together.
// The lists stay on the server, so nobody can read the answers in the page. deep-db.json is made by tools/deep/build.py.
const DB=require('./deep-db.json'),FROZEN=require('./deep-frozen.json');
const PTS=[10,15,30,60,85,100],NAME=['Surface','Decoy','Shallow','Uncommon','Deep cut','The pearl'];
const strip=s=>String(s).slice(0,80).toLowerCase().replace(/ø/g,'o').replace(/ł/g,'l').replace(/æ/g,'ae').replace(/œ/g,'oe').replace(/ß/g,'ss').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[-/–_.]/g,' ').replace(/[^a-z0-9+#& ]/g,'').replace(/ +/g,' ').trim(),key=s=>s.replace(/ /g,'');
const hash=s=>{let h=2166136261;for(const c of String(s)){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}h^=h>>>15;h=Math.imul(h,2246822507);h^=h>>>13;return h>>>0};
const rng=seed=>{let a=hash(seed);return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
// ---- themed lists
// Two kinds of list: ranked by hand, with the points written next to the answers (a), or up to thousands of answers in
// order of how well known they are (l), where the points come from the place in that order. Unpacked only when needed.
const SETS={},RAW=new Map,CAP=7e4;let held=0;
const rank=(n,i)=>{const a=Math.min(6,Math.ceil(n*.12)),c=a+Math.min(24,Math.ceil(n*.2)),d=c+Math.min(200,Math.ceil(n*.3));return i<a?0:i<c?2:i<d?3:4};
// Gives a ranked list its points. The pearl is deep, but still something a person could think of.
function price(list,id,n=list.length){const known=Math.min(n*.85,1200);list.forEach((x,i)=>{x.t=x.decoy?1:rank(list.length,i);x.h=x.t===4&&x.o<known});let q=list.filter(x=>x.t===4&&x.o<Math.min(known,900)&&key(x.n[0]).length>3);q=q.length>3?q.slice(Math.floor(q.length*.3)):list.filter(x=>x.t===4).slice(0,8);if(!q.length)q=list.filter(x=>x.t===3);q[hash(id)%q.length].t=5;return list}
function unpack(id,s){if(s.l){const c=new Set(s.c);return price(s.l.split('|').map((x,i)=>({n:x.split('='),t:0,o:i,decoy:c.has(i)})),id)}const list=[];for(const[p,l]of Object.entries(s.a))if(l)for(const x of l.split('|'))list.push({n:x.split('='),t:PTS.indexOf(+p)});let hand=0;for(const x of list)if(x.t===4)x.h=hand++<s.h;return list}
for(const[id,s]of Object.entries(DB.sets))SETS[id]={id,t:s.t,q:s.q,x:s.x,size:s.n,ranked:!!s.l,exact:!!s.z,get list(){let l=RAW.get(id);if(l)RAW.delete(id);else{l=unpack(id,s);held+=l.length}RAW.set(id,l);while(held>CAP&&RAW.size>1){const k=RAW.keys().next().value;held-=RAW.get(k).length;RAW.delete(k)}return l}};
const WORDS=DB.words.split(' '),ALL=[...WORDS,...DB.rare.split(' ')],KNOWN=new Map(ALL.map((w,i)=>[w,i])),COMMON=WORDS.length;
const low=s=>s.replace(/[^a-z]/g,''),V='aeiou';
// ---- rules that turn a list into a harder prompt
const RULE={
 b:{f:(s,v)=>s[0]===v,q:v=>`that starts with ${v.toUpperCase()}`,v:[...'abcdefghilmnoprstw']},
 e:{f:(s,v)=>low(s).endsWith(v),q:v=>`that ends with ${v.toUpperCase()}`,v:[...'aenrstydlo']},
 h:{f:(s,v)=>low(s).includes(v),q:v=>`with the letter ${v.toUpperCase()} in it`,v:[...'kvwzxyjbfg']},
 two:{f:s=>s.includes(' '),q:()=>'that is two words or more',v:['']},
 one:{f:s=>!s.includes(' ')&&low(s).length>=8,q:()=>'that is one long word, eight letters or more',v:['']},
 sh:{f:s=>!s.includes(' ')&&low(s).length<=5,q:()=>'with five letters or fewer',v:['']},
 dbl:{f:s=>/([a-z])\1/.test(s),q:()=>'with a double letter in it',v:['']},
 vow:{f:s=>V.includes(s[0]),q:()=>'that starts with a vowel',v:['']},
 noe:{f:s=>!/[ea]/.test(s),q:()=>'with no A and no E in it',v:['']}};
// ---- word prompts
const P=[],BY=new Map,add=p=>{P.push(p);BY.set(p.id,p)};
const CAPS=new Set('usa uk uae nyc dc tv bmw gmc mg tvr amc byd nsu dkw zil gaz zaz ssc vw mri ct er iv iss usb bmx mma f1 atv rv suv blt hp xo kfc ufo cd vhs edm pe asl atm tsa bbq cod gta fnaf lol wow tf2 csgo pubg dnd rpg ak47 ar15 php sql html css xml uv m80 iq dvd ii iii iv vi vii xl nba nfl fdr jfk lbj mpb dj ac rotc thx cmb ipa id diy'.split(' ')),nice=s=>s.split(' ').map(w=>CAPS.has(w)?w.toUpperCase():w.replace(/^\w/,c=>c.toUpperCase())).join(' ');
const W=(id,q,f,decoy='')=>add({id:'w-'+id,t:'words',q,w:f,decoy:decoy.split(' ')});
for(const[v,d]of Object.entries({q:'quixotic quokka',x:'xylophone xenophobia',z:'zeitgeist zephyr',j:'juxtapose jubilant',k:'kerfuffle knickknack',y:'yonder yacht',v:'vivacious vortex',u:'ubiquitous umami',o:'onomatopoeia obsequious',i:'idiosyncratic ineffable'}))W('b-'+v,`Name a word that starts with ${v.toUpperCase()}`,s=>s[0]===v&&s.length>2,d);
for(const[v,d]of Object.entries({squ:'squeamish squelch',ph:'phlegm phosphorescent',gn:'gnocchi gnarly',kn:'knapsack knoll',wr:'wrath writhe',psy:'psychedelic psyche',sch:'schadenfreude schmooze',thr:'threshold throng',bl:'blubber blasphemy',cr:'crepuscular crustacean',fl:'flabbergasted flummox',gl:'glockenspiel glutton',sw:'swashbuckle swivel',tw:'twilight tweezers',sn:'snorkel snafu',sl:'slumber slither',mis:'mischievous misnomer',non:'nonchalant nonsense',over:'overwhelm overzealous',under:'underwhelm underdog',out:'outlandish outrageous',super:'supercalifragilistic superfluous',inter:'intergalactic interlude',anti:'antidisestablishmentarianism antihistamine',semi:'semicolon semiaquatic',micro:'microcosm microwave',tele:'telekinesis telepathy',trans:'transcend translucent',photo:'photosynthesis photogenic',back:'backgammon backstab',hand:'handkerchief handicap',water:'watermelon waterfall',sun:'sunflower sundae',fire:'firefly firecracker',cat:'catastrophe catacomb',dog:'dogma doge',ant:'antagonist antarctic',man:'mannequin manatee',car:'carnivore caricature',pan:'pandemonium pangolin',ham:'hamburger hammock',can:'candelabra canoe',star:'starfish starboard',butter:'butterfly butterscotch'}))W('s-'+v,`Name a word that starts with ${v.toUpperCase()}`,s=>s.startsWith(v)&&s.length>v.length,d);
for(const[v,d]of Object.entries({ology:'mixology ornithology',ism:'antidisestablishmentarianism plagiarism',ness:'loch weirdness',phobia:'arachnophobia trypophobia',graph:'polygraph seismograph',ship:'spaceship battleship',less:'nevertheless relentless',able:'unbelievable formidable',ette:'silhouette baguette',ious:'supercilious mischievous',tion:'procrastination hallucination',ment:'discombobulatement embarrassment',ow:'marshmallow meow',oo:'kangaroo igloo',ck:'aardvark knapsack',ght:'fortnight knight',mb:'catacomb honeycomb',ze:'bulldoze kamikaze',que:'mystique opaque',th:'behemoth labyrinth',atch:'crosshatch eyepatch',ight:'copyright dynamite',ook:'gobbledygook rook',ing:'lightning thing',ly:'butterfly literally',man:'talisman snowman',us:'octopus platypus',i:'spaghetti bikini',a:'umbrella pizza',o:'flamingo volcano',u:'tofu haiku',x:'phoenix sphinx',z:'quartz waltz',b:'cobweb thumb',f:'mischief dwarf',c:'sarcastic garlic',p:'ketchup asleep',k:'aardvark peacock',w:'rainbow scarecrow'}))W('e-'+v,`Name a word that ends with ${v.toUpperCase()}`,s=>s.endsWith(v)&&s.length>Math.max(2,v.length),d);
for(const[v,d]of Object.entries({eau:'plateau chateau',qui:'mosquito tranquil',zz:'jacuzzi razzmatazz',xy:'galaxy oxygen',cat:'education scathing',ear:'heart pearl',rat:'celebrate democratic',age:'teenager sausage',ice:'police juice',eat:'theater weather',art:'cartoon heartbeat',ten:'kitten potential',ape:'grape skyscraper',bee:'beetle frisbee',pig:'pigeon pigment',ham:'champion hamster',hen:'kitchen stonehenge',owl:'bowling growl',egg:'veggie beggar',tea:'steal meteor',oat:'throat goat',rain:'brain trainer',men:'mention amendment',her:'together mother',win:'twin window',end:'friend calendar',old:'golden threshold',over:'hangover discovery',igh:'nightmare highlight',ough:'dough thorough',ph:'elephant dolphin',mm:'mammal dilemma',rr:'mirror burrito',cq:'acquire racquet',dg:'gadget budget',tch:'butterscotch kitchen',nny:'penny skinny',aw:'awkward strawberry',wk:'awkward hawk',xt:'mixture context',hy:'rhythm hypnotize',mn:'autumn column',bt:'doubt subtle',sth:'asthma isthmus'}))if(d)W('c-'+v,`Name a word with ${v.toUpperCase()} in it`,s=>s.includes(v)&&s!==v,d);
W('novow','Name a word with no A, E, I, O or U',s=>!/[aeiou]/.test(s)&&s.length>1&&/y/.test(s),'rhythm nymph');
W('pal','Name a word that reads the same backwards',s=>s.length>2&&s===[...s].reverse().join(''),'racecar kayak');
W('alt','Name a word that uses only one vowel, but uses it twice or more',s=>{const v=s.match(/[aeiou]/g)||[];return v.length>1&&new Set(v).size===1&&!/y/.test(s)},'banana cheese');
W('five','Name a word with all five vowels in it',s=>[...V].every(v=>s.includes(v)),'sequoia education');
W('iso','Name a word of eight letters or more that never repeats a letter',s=>s.length>7&&new Set(s).size===s.length,'background triangles');
W('twodbl','Name a word with two sets of double letters',s=>(s.match(/([a-z])\1/g)||[]).length>1,'balloon committee');
W('se','Name a word that starts and ends with the same letter',s=>s.length>3&&s[0]===s.at(-1),'windowsill kayak');
W('vowsand','Name a word that starts and ends with a vowel',s=>s.length>3&&V.includes(s[0])&&V.includes(s.at(-1)),'umbrella avocado');
W('long','Name a word with twelve letters or more',s=>s.length>11,'supercalifragilistic discombobulate');
W('three','Name a three letter word with an X, Q, Z or J in it',s=>s.length===3&&/[xqzj]/.test(s),'zen fox');
W('toprow','Name a word you can type using only the top row of a keyboard (QWERTYUIOP)',s=>s.length>3&&/^[qwertyuiop]+$/.test(s),'typewriter pepper');
W('homerow','Name a word you can type using only the middle row of a keyboard (ASDFGHJKL)',s=>s.length>2&&/^[asdfghjkl]+$/.test(s),'alfalfa salad');
W('lefthand','Name a word of five letters or more you type with only your left hand',s=>s.length>4&&/^[qwertasdfgzxcvb]+$/.test(s),'stewardesses sweater');
W('abc','Name a word of four letters or more with its letters in alphabetical order',s=>s.length>3&&[...s].every((c,i)=>!i||c>=s[i-1]),'almost biopsy');
W('notes','Name a word you can play on a piano, using only the letters A to G',s=>s.length>2&&/^[a-g]+$/.test(s),'cabbage baggage');
W('ends3','Name a word with three consonants in a row at the end',s=>s.length>4&&/[^aeiouy]{3}$/.test(s),'strength lengths');
W('starts3','Name a word that starts with three consonants',s=>s.length>3&&/^[^aeiouy]{3}/.test(s),'spaghetti schnitzel');
W('vv','Name a word with three vowels in a row',s=>/[aeiou]{3}/.test(s),'beautiful queue');
W('qnou','Name a word with a Q in it that does not start with Q',s=>s.indexOf('q')>0,'mosquito unique');
W('no-e','Name a word of seven letters or more with no E and no A',s=>s.length>6&&!/[ae]/.test(s),'floccinaucinihilipilification rhythm');
for(const base of['PLANETS','KITCHEN','BLANKET','THUNDER','PIRATES','MONSTER','GARDEN','STREAM','CHAPTER','CRYSTAL','ORCHARD','LANTERN','HARVEST','CABINET','PLASTIC','TREASURE','SANDWICH','DINOSAUR','FOUNTAIN','NOTEBOOK','MIDNIGHT','ELEPHANT','CHAMPION','SUBMARINE','ADVENTURE']){const n={};for(const c of base.toLowerCase())n[c]=(n[c]||0)+1;W('l-'+base.toLowerCase(),`Name a word of four letters or more you can spell with the letters in ${base}`,s=>{if(s.length<4||s===base.toLowerCase())return false;const m={};for(const c of s)if((m[c]=(m[c]||0)+1)>(n[c]||0))return false;return true})}
// Every themed list, then the same lists with a rule on top. Only rules that leave enough to say survive.
for(const s of Object.values(SETS))add({id:s.id,t:s.t,q:s.q,set:s.id});
// Which rules leave enough to say is worked out when the lists are built (tools/deep/finish.js).
const WHO=s=>/^(actor|artist|gamechar|cartoonchar|disneychar|simpsons)$/.test(s.id)||/^(people|sports)$/.test(s.t)&&!/ (name|team)$/.test(s.q)&&s.ranked&&!s.id.startsWith('wn-'),tail=(s,R,v)=>{const q=R.q(v);return WHO(s)?q.replace(/^that (starts|ends)/,'whose name $1').replace(/^that is/,'whose name is').replace('in it','in their name').replace(/^with five/,'whose name has five'):q};
const ruleOf=k=>{const r=Object.keys(RULE).find(r=>k.startsWith(r)&&k.length===r.length+RULE[r].v[0].length&&RULE[r].v.includes(k.slice(r.length)));return[r,k.slice(r.length)]};
for(const[id,l]of Object.entries(DB.rules||{}))for(const k of l){const[r,v]=ruleOf(k),s=SETS[id];add({id:`${id}.${k}`,t:s.t,q:`${s.q} ${tail(s,RULE[r],v)}`,set:id,r,v,hard:true})}
// Odder corners of the map and the shelf come later in a dive.
const ODD=/^(in-(?!(gb|ca|mx|fr|it|de|es|jp|cn|in|au|br)$)|us-(ak|de|id|mt|nd|sd|wy|vt|nh|ri|ne|ks|ia|wv|ar|ms|ct|nm)$|dnd|chess-open|f1|nobel$|romanemp$|volcano$|nhl$|ufc$|pk-(ability|item)|leader$|general$|worlduni$|airline$)/;
for(const p of P)if(p.set===p.id&&ODD.test(p.id))p.hard=true;
// ---- opening a prompt: its list, its tiers and a quick way to look things up. The last few hundred are kept.
const open=new Map;let big=0;
function get(id){let b=open.get(id);if(b){open.delete(id);open.set(id,b);return b}const p=BY.get(id);if(!p)return null;let list;
 if(p.w){const l=ALL.filter(p.w),n=l.length,a=Math.min(6,Math.ceil(n*.12)),c=a+Math.min(24,Math.ceil(n*.2)),d=c+Math.min(160,Math.ceil(n*.35));list=l.map((w,i)=>({n:[w],t:i<a?0:i<c?2:i<d?3:4}));
  for(const w of p.decoy||[]){const x=list.find(y=>y.n[0]===w);if(x)x.t=1}
  // The pearl: a real word, rare, but one somebody could actually think of.
  const pool=list.filter(x=>x.t===4&&KNOWN.get(x.n[0])<Math.min(COMMON,42000)),q=pool.length?pool:list.filter(x=>x.t>=3);q[Math.floor((.45+hash(id)%50/100)*q.length)].t=5}
 else{const s=SETS[p.set],R=p.r&&RULE[p.r];list=s.list;if(R){list=list.filter(x=>x.n.some(n=>R.f(n,p.v))).map(x=>{const n=x.n.filter(n=>R.f(n,p.v));return{n,o:x.o,decoy:x.decoy,t:x.t<3&&n[0]!==x.n[0]?3:x.t,h:x.h}});if(s.ranked)price(list,id,s.size);else{
   list.sort((a,b)=>(a.t===1?2:a.t)-(b.t===1?2:b.t));let k=0;for(const x of list)if(x.t!==1&&x.t!==5){if(k<4)x.t=0;else if(k<11&&x.t>2)x.t=2;k++}
   if(!list.some(x=>x.t===5)){const deep=list.filter(x=>x.t===4),near=deep.some(x=>x.h)?deep.filter(x=>x.h):deep.slice(0,12);const q=near.length?near:list.filter(x=>x.t===3);if(q.length)q[hash(id)%q.length].t=5}}}}
 const m=new Map;list.forEach((x,i)=>x.n.forEach(n=>{const k=key(n);if(!m.has(k))m.set(k,i)}));
 b={...p,list,m,drop:p.set?SETS[p.set].x:[],exact:!!(p.w||SETS[p.set].exact),word:p.t==='words'};open.set(id,b);big+=list.length;while(open.size>1&&(open.size>260||big>CAP)){const k=open.keys().next().value;big-=open.get(k).list.length;open.delete(k)}return b}
function* forms(b,s){const w=s.split(' ');yield s;if(/^(the|a|an|my|some) /.test(s))yield w.slice(1).join(' ');for(const d of b.drop){if(s.endsWith(' '+d))yield s.slice(0,-d.length-1);if(s.startsWith(d+' '))yield s.slice(d.length+1)}}
const plural=k=>[k,k+'s',k.replace(/s$/,''),k.replace(/es$/,''),k.replace(/ies$/,'y'),k.replace(/y$/,'ies'),k+'es'];
// How many typing slips apart two words are, counting a swapped pair as one. Gives up past max.
function slips(a,b,max){if(Math.abs(a.length-b.length)>max)return 9;let p2=[],p=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){const c=[i];let lo=i;for(let j=1;j<=b.length;j++){let v=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]!==b[j-1]));if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])v=Math.min(v,p2[j-2]+1);c[j]=v;if(v<lo)lo=v}if(lo>max)return 9;p2=p;p=c}return p[b.length]}
// {i} is an answer, {near} is a spelling to confirm, {} is not on the list, {why} is a real answer that breaks the rule.
function find(id,text){const b=get(id);if(!b)return{};const s=strip(text);if(!s)return{};
 for(const f of forms(b,s))for(const k of b.exact?[key(f)]:plural(key(f)))if(b.m.has(k))return{i:b.m.get(k)};
 const kk=key(s);if(b.exact){if(KNOWN.has(kk))return{why:'That word does not fit the prompt.'};return{}}
 if(b.r){const full=get(b.set);for(const f of forms(full,s))for(const k of plural(key(f)))if(full.m.has(k))return{why:`Right idea, but it has to be one ${RULE[b.r].q(b.v)}.`}}
 if(kk.length>3){const max=kk.length>6?2:1;let best=9,at=-1;for(const f of forms(b,s)){const q=key(f);for(const[k,i]of b.m){if(k.length<4||Math.abs(k.length-q.length)>max)continue;const d=slips(q,k,max);if(d>max)continue;if(d<best||d===best&&b.list[i].t<b.list[at].t){best=d;at=i;if(d===1&&b.list[i].t<3)break}}}if(best<=max)return{near:label(b,at)}}
 return{}}
const label=(b,i)=>b.word?b.list[i].n[0]:nice(b.list[i].n[0]);
const show=(b,i)=>({t:b.list[i].t,pts:PTS[b.list[i].t],name:label(b,i)});
// Everything on the list, by tier. Very long lists show a fair sample of the deep end.
function sheet(id,mine=''){const b=get(id);if(!b)return null;const r=rng('sheet'+id);return{id,q:b.q,total:b.list.length,tiers:PTS.map((p,t)=>{const l=[];b.list.forEach((x,i)=>x.t===t&&l.push(i));let v=l;if(l.length>160)v=[...l].sort(()=>r()-.5).slice(0,160);return{t,n:l.length,list:v.map(i=>label(b,i)).sort((a,c)=>a<c?-1:1)}})}}
const pearl=id=>{const b=get(id),i=b.list.findIndex(x=>x.t===5);return i<0?'':label(b,i)};
// ---- putting dives together: a mix of themes, never the same list twice, and families of lists (towns, rhymes) kept in check
const LOAD={movie:6,song:6,by:4,act:2,book:3,pk:3,in:4,us:4,cont:2,rh:4,sy:6,pre:4,post:4,adj:1,verb:1,wn:10},fam=p=>p.w?'w'+(p.id.match(/^w-([bsecl])-/)?.[1]||''):p.r?p.set:/^([a-z]+)-/.exec(p.id)?.[1]||p.id;
// For each theme: the groups of prompts, and how often each group should come up.
const mix=f=>{const o={};for(const p of P)if(f(p)){const g=fam(p),t=o[p.t]=o[p.t]||new Map;(t.get(g)||t.set(g,[]).get(g)).push(p)}for(const t in o){let sum=0;o[t]=[...o[t]].map(([g,l])=>({g,l,to:sum+=Math.min(l.length,LOAD[g]||(g[0]==='w'&&g.length<3?2:1))}))}return o};
const ALLP=mix(()=>true),EASY=mix(p=>!p.hard),KINDS='ideas ideas words words nature food things culture places screen music games sports people'.split(' ');
function deal(seed,avoid=new Set,n=7){const r=rng(seed),used=new Set,out=[],take=t=>{const gs=(r()<.55&&EASY[t])||ALLP[t];for(let k=0;k<300;k++){const at=r()*gs.at(-1).to,g=gs.find(x=>at<x.to),p=g.l[r()*g.l.length|0];if(avoid.has(p.id)||used.has(p.id)||p.set&&used.has('s'+p.set)||LOAD[g.g]&&k<250&&used.has('f'+g.g))continue;used.add(p.id).add('f'+g.g);if(p.set)used.add('s'+p.set);return out.push(p)}};
 const kinds=[...KINDS];for(let i=kinds.length;i>1;){const j=r()*i--|0;[kinds[i],kinds[j]]=[kinds[j],kinds[i]]}
 for(let i=0;out.length<n;i++)take(kinds[i%kinds.length]);
 return out.sort((a,b)=>!!(a.hard||a.w)-!!(b.hard||b.w)).map(p=>p.id)}
const EPOCH=Date.UTC(2026,11,1),dayNo=d=>Math.floor((Date.parse(d)-EPOCH)/864e5)+1,dayOf=n=>new Date(EPOCH+(n-1)*864e5).toISOString().slice(0,10);
// The daily dives and the theme chapters are written down in deep-frozen.json, so adding lists never changes a dive
// somebody has played. Past the last day written down, days are dealt in order, and no prompt returns within two weeks.
const DAYS=[null,...FROZEN.days.map(l=>l.split(' '))];
function daily(d){const n=Math.max(1,dayNo(d));while(DAYS.length<=n)DAYS.push(deal('daily'+DAYS.length,new Set(DAYS.slice(-14).flat())));return DAYS[n]}
// Until this update a finished prompt was saved as a place on the list. These are the names those places had.
const was=(d,k,i)=>FROZEN.old[dayNo(d)]?.[k]?.split('|')[i]??null,at=(id,name)=>{const i=get(id)?.m.get(key(String(name)));return i??null};
const THEMES={nature:'Wild things',food:'The galley',screen:'Screen time',music:'Turn it up',games:'Press start',sports:'Game day',people:'Names and faces',places:'All over the map',culture:'Pop and myth',things:'Things',ideas:'Loose ideas',words:'Wordplay'};
const CH={};for(const t in THEMES)CH[t]=(FROZEN.ch[t]||[]).map(l=>l.split(' '));
const chapter=(t,n)=>Object.hasOwn(CH,t)&&CH[t][n-1]||null;
const q=id=>BY.get(id)?.q,stats=()=>({prompts:P.length,answers:DB.total||0,lists:Object.keys(SETS).length,words:ALL.length});
module.exports={RULE,DAYS,fam,hash,at,was,PTS,NAME,SETS,P,BY,THEMES,CH,get,find,show,sheet,pearl,deal,daily,dayNo,dayOf,chapter,q,stats,strip,rng};

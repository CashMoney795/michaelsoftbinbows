// Deep Cuts: the answer database, how answers are matched and priced, and how every dive is put together.
// The lists stay on the server, so nobody can read the answers in the page. deep-db.json is made by tools/deep/build.py.
const DB=require('./deep-db.json');
const PTS=[10,15,30,60,85,100],NAME=['Surface','Decoy','Shallow','Uncommon','Deep cut','The pearl'];
const strip=s=>String(s).slice(0,80).toLowerCase().replace(/ø/g,'o').replace(/ł/g,'l').replace(/æ/g,'ae').replace(/œ/g,'oe').replace(/ß/g,'ss').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[-/–_.]/g,' ').replace(/[^a-z0-9+#& ]/g,'').replace(/ +/g,' ').trim(),key=s=>s.replace(/ /g,'');
const hash=s=>{let h=2166136261;for(const c of String(s)){h^=c.charCodeAt(0);h=Math.imul(h,16777619)}h^=h>>>15;h=Math.imul(h,2246822507);h^=h>>>13;return h>>>0};
const rng=seed=>{let a=hash(seed);return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
// ---- themed lists
const SETS={};for(const[id,s]of Object.entries(DB.sets)){const list=[];for(const[p,l]of Object.entries(s.a))if(l)for(const x of l.split('|'))list.push({n:x.split('='),t:PTS.indexOf(+p)});let hand=0;for(const x of list)if(x.t===4)x.h=hand++<s.h;SETS[id]={id,t:s.t,q:s.q,x:s.x,list}}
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
// Lists where asking about letters is fair, and lists too short or too loose for it.
const LETTER='animal mammal dog fish insect reptile flower vegetable dessert drink candy sauce occupation sport instrument genre country capital river island mountain language color car superhero videogame fruit cheese tree bird spice fabric dance bread city pokemon boardgame weapon clothing furniture vehicle tool kitchen subject costume dino gem element2 pizza'.split(' ');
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
for(const id of LETTER){const s=SETS[id],art=/^Name (a|an) (kind|type|breed|style|genre) /.test(s.q)||/ that | with /.test(s.q);for(const[r,R]of Object.entries(RULE)){if(r==='two'&&/dog|costume|pokemon|dino|element/.test(id))continue;for(const v of R.v){const l=s.list.filter(x=>x.n.some(n=>R.f(n,v)));if(l.length<24||l.filter(x=>x.t<3).length<5||l.length>s.list.length*.8)continue;add({id:`${id}.${r}${v}`,t:s.t,q:`${s.q} ${R.q(v)}`,set:id,r,v,hard:true})}}}
// ---- opening a prompt: its list, its tiers and a quick way to look things up. The last few hundred are kept.
const open=new Map;
function get(id){let b=open.get(id);if(b){open.delete(id);open.set(id,b);return b}const p=BY.get(id);if(!p)return null;let list;
 if(p.w){const l=ALL.filter(p.w),n=l.length,a=Math.min(6,Math.ceil(n*.12)),c=a+Math.min(24,Math.ceil(n*.2)),d=c+Math.min(160,Math.ceil(n*.35));list=l.map((w,i)=>({n:[w],t:i<a?0:i<c?2:i<d?3:4}));
  for(const w of p.decoy||[]){const x=list.find(y=>y.n[0]===w);if(x)x.t=1}
  // The pearl: a real word, rare, but one somebody could actually think of.
  const pool=list.filter(x=>x.t===4&&KNOWN.get(x.n[0])<Math.min(COMMON,42000)),q=pool.length?pool:list.filter(x=>x.t>=3);q[Math.floor((.45+hash(id)%50/100)*q.length)].t=5}
 else{const s=SETS[p.set],R=p.r&&RULE[p.r];list=s.list;if(R){list=list.filter(x=>x.n.some(n=>R.f(n,p.v))).map(x=>({n:[...x.n.filter(n=>R.f(n,p.v)),...x.n.filter(n=>!R.f(n,p.v))].slice(0,x.n.filter(n=>R.f(n,p.v)).length),t:x.t<3&&!R.f(x.n[0],p.v)?3:x.t,h:x.h}));
   list.sort((a,b)=>(a.t===1?2:a.t)-(b.t===1?2:b.t));let k=0;for(const x of list)if(x.t!==1&&x.t!==5){if(k<4)x.t=0;else if(k<11&&x.t>2)x.t=2;k++}
   if(!list.some(x=>x.t===5)){const deep=list.filter(x=>x.t===4),near=deep.some(x=>x.h)?deep.filter(x=>x.h):deep.slice(0,12);const q=near.length?near:list.filter(x=>x.t===3);if(q.length)q[hash(id)%q.length].t=5}}}
 const m=new Map;list.forEach((x,i)=>x.n.forEach(n=>{const k=key(n);if(!m.has(k))m.set(k,i)}));
 b={...p,list,m,drop:p.set?SETS[p.set].x:[]};open.set(id,b);if(open.size>260)open.delete(open.keys().next().value);return b}
function* forms(b,s){const w=s.split(' ');yield s;if(/^(the|a|an|my|some) /.test(s))yield w.slice(1).join(' ');for(const d of b.drop){if(s.endsWith(' '+d))yield s.slice(0,-d.length-1);if(s.startsWith(d+' '))yield s.slice(d.length+1)}}
const plural=k=>[k,k+'s',k.replace(/s$/,''),k.replace(/es$/,''),k.replace(/ies$/,'y'),k.replace(/y$/,'ies'),k+'es'];
// How many typing slips apart two words are, counting a swapped pair as one. Gives up past max.
function slips(a,b,max){if(Math.abs(a.length-b.length)>max)return 9;let p2=[],p=[...Array(b.length+1).keys()];for(let i=1;i<=a.length;i++){const c=[i];let lo=i;for(let j=1;j<=b.length;j++){let v=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]!==b[j-1]));if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])v=Math.min(v,p2[j-2]+1);c[j]=v;if(v<lo)lo=v}if(lo>max)return 9;p2=p;p=c}return p[b.length]}
// {i} is an answer, {near} is a spelling to confirm, {} is not on the list, {why} is a real answer that breaks the rule.
function find(id,text){const b=get(id);if(!b)return{};const s=strip(text);if(!s)return{};
 for(const f of forms(b,s))for(const k of b.w?[key(f)]:plural(key(f)))if(b.m.has(k))return{i:b.m.get(k)};
 const kk=key(s);if(b.w){if(KNOWN.has(kk))return{why:'That word does not fit the prompt.'};return{}}
 if(b.r){const full=get(b.set);for(const f of forms(full,s))for(const k of plural(key(f)))if(full.m.has(k))return{why:`Right idea, but it has to be one ${RULE[b.r].q(b.v)}.`}}
 if(kk.length>3){const max=kk.length>6?2:1;let best=9,at=-1;for(const f of forms(b,s)){const q=key(f);for(const[k,i]of b.m){if(k.length<4||Math.abs(k.length-q.length)>max)continue;const d=slips(q,k,max);if(d>max)continue;if(d<best||d===best&&b.list[i].t<b.list[at].t){best=d;at=i;if(d===1&&b.list[i].t<3)break}}}if(best<=max)return{near:label(b,at)}}
 return{}}
const label=(b,i)=>b.w?b.list[i].n[0]:nice(b.list[i].n[0]);
const show=(b,i)=>({t:b.list[i].t,pts:PTS[b.list[i].t],name:label(b,i)});
// Everything on the list, by tier. Very long lists show a fair sample of the deep end.
function sheet(id,mine=''){const b=get(id);if(!b)return null;const r=rng('sheet'+id);return{id,q:b.q,total:b.list.length,tiers:PTS.map((p,t)=>{const l=[];b.list.forEach((x,i)=>x.t===t&&l.push(i));let v=l;if(l.length>160)v=[...l].sort(()=>r()-.5).slice(0,160);return{t,n:l.length,list:v.map(i=>label(b,i)).sort((a,c)=>a<c?-1:1)}})}}
const pearl=id=>{const b=get(id),i=b.list.findIndex(x=>x.t===5);return i<0?'':label(b,i)};
// ---- putting dives together: a mix of themes, one or two word prompts, never the same list twice
const POOL={};for(const p of P)(POOL[p.t]=POOL[p.t]||[]).push(p);
const IDEAS=P.filter(p=>p.t==='ideas');
function deal(seed,avoid=new Set,n=7){const r=rng(seed),used=new Set,out=[],take=(l,easy)=>{for(let k=0;k<200;k++){const p=l[r()*l.length|0];if(easy&&p.hard||avoid.has(p.id)||used.has(p.id)||p.set&&used.has('s'+p.set))continue;used.add(p.id);if(p.set)used.add('s'+p.set);return out.push(p)}};
 const kinds=['ideas','nature','food','things','words','culture','places','ideas','words'];for(let i=kinds.length;i>1;){const j=r()*i--|0;[kinds[i],kinds[j]]=[kinds[j],kinds[i]]}
 for(let i=0;i<n;i++){const t=kinds[i%kinds.length];take(POOL[t],r()<.45)}while(out.length<n)take(P);
 return out.sort((a,b)=>!!(a.hard||a.w)-!!(b.hard||b.w)).map(p=>p.id)}
const EPOCH=Date.UTC(2026,11,1),dayNo=d=>Math.floor((Date.parse(d)-EPOCH)/864e5)+1,dayOf=n=>new Date(EPOCH+(n-1)*864e5).toISOString().slice(0,10);
// A prompt that was in a daily dive does not come back in one for two weeks. Days are worked out in order, once.
const DAYS=[null];
function daily(d){const n=Math.max(1,dayNo(d));while(DAYS.length<=n)DAYS.push(deal('daily'+DAYS.length,new Set(DAYS.slice(-14).flat())));return DAYS[n]}
const THEMES={nature:'Wild things',food:'The galley',places:'All over the map',culture:'Pop and myth',things:'Things',ideas:'Loose ideas',words:'Wordplay'};
// Theme chapters: every prompt of a theme is used at most once, five to a chapter, gentle ones first.
const CH={};for(const t in THEMES){const l=[...POOL[t]].sort((a,b)=>hash(t+a.id)-hash(t+b.id)),n=Math.min(30,Math.floor(l.length/5)),c=[...Array(n)].map(()=>[]);for(const p of l){const x=c.filter(y=>y.length<5&&!(p.set&&y.some(z=>z.set===p.set))).sort((a,b)=>a.filter(z=>z.hard).length-b.filter(z=>z.hard).length||a.length-b.length)[0];x?.push(p)}CH[t]=c.map(y=>y.sort((a,b)=>!!a.hard-!!b.hard).map(p=>p.id))}
const chapter=(t,n)=>Object.hasOwn(CH,t)&&CH[t][n-1]||null;
const q=id=>BY.get(id)?.q,stats=()=>({prompts:P.length,answers:Object.values(SETS).reduce((n,s)=>n+s.list.length,0),words:ALL.length});
module.exports={PTS,NAME,SETS,P,BY,THEMES,CH,get,find,show,sheet,pearl,deal,daily,dayNo,dayOf,chapter,q,stats,strip,rng};

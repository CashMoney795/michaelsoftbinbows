// The shop catalogue and standing rules. Browser and server both load this file, so prices can never disagree.
(root=>{
const L=(slot,list)=>list.map(([k,name,price])=>({id:slot+'-'+k,type:slot,key:k,name,price}));
const E=(k,name,earn,need,c)=>({id:'ti-'+k,type:'title',name,earn,need,c});
const ITEMS=[
 ...L('color',[['sky','Sky',0],['lime','Lime',0],['tangerine','Tangerine',40],['bubblegum','Bubblegum',40],['sunny','Sunny',50],['mint','Mint',60],['grape','Grape',60],['cherry','Cherry',60],['chrome','Chrome',300],['gold','Solid gold',600],['prism','Prism gel',900]]),
 ...L('face',[['smile','Smile',0],['smug','Smug',60],['sleepy','Sleepy',60],['starry','Starstruck',140],['shades','Shades',200]]),
 ...L('hat',[['none','No hat',0],['sprout','Sprout',50],['cap','Ball cap',80],['snorkel','Snorkel',100],['phones','Headphones',120],['propeller','Propeller beanie',180],['halo','Halo',350],['crown','Crown',700]]),
 ...L('prop',[['none','Empty hands',0],['balloon','Balloon',70],['scarf','Scarf',90],['fishbowl','Fishbowl',160],['cape','Cape',240],['wings','Butterfly wings',320]]),
 ...L('aura',[['none','No aura',0],['bubbles','Bubble cloud',150],['sunburst','Sunburst',260],['orbit','Orbit',400],['aurora','Aurora',650]]),
 {id:'ti-new',type:'title',name:'Fresh Off the Elevator',price:0},{id:'ti-loiter',type:'title',name:'Professional Loiterer',price:60},{id:'ti-splash',type:'title',name:'Certified Splash Hazard',price:140},{id:'ti-main',type:'title',name:'Main Character (Alleged)',price:260},{id:'ti-mayor',type:'title',name:'Mayor of Nothing',price:450},{id:'ti-weather',type:'title',name:'The Weather Itself',price:900},
 E('cousin','Fourth Cousin','Win 3 games of Reel Cousins',s=>s.wins.reel>=3,['#c23a18','#c96400']),E('spell','Spellcheck Survivor','Beat Autocorrect in Spellbrawl',s=>s.flags.boss,['#2f7d14','#4a8a0c']),E('sun','Sun Collector','Clear every sun in Plinkadilly',s=>s.flags.suns,['#a85a00','#c27700']),
 E('park','Ballpark Figure','Average under 2× in Ballpark',s=>s.flags.park,['#0572a8','#0a8f86']),E('deep','Bottom Feeder','Dive 5,000 m in Deep Cuts',s=>s.flags.deep,['#0b2a6b','#0f7fae']),E('blob','Head of the Mob','Win Blob Mob against anyone',s=>s.flags.blob,['#a3218f','#c8386a']),E('bluff','Headliner','Finish a Bluffoon run',s=>s.flags.bluff,['#7a1fb0','#c22a5a']),E('chess','Has Left You on Check','Win at Check, Please on Hard, or live',s=>s.flags.chess,['#23323d','#4c6675']),
 E('live','Certified Human','Win 5 live matches',s=>s.flags.livewins>=5,['#0a7a3c','#0a8f9c']),
 {id:'nm-plain',type:'name',name:'Plain',price:0},{id:'nm-kelp',type:'name',name:'Kelp',price:70},{id:'nm-soda',type:'name',name:'Cream soda',price:180},{id:'nm-wave',type:'name',name:'Big wave',price:300},{id:'nm-prism',type:'name',name:'Prism',price:480},{id:'nm-glow',type:'name',name:'Firefly',price:620},
 {id:'bb-paper',type:'bubble',name:'Paper',price:0},{id:'bb-glass',type:'bubble',name:'Glass',price:80},{id:'bb-lagoon',type:'bubble',name:'Lagoon',price:160},{id:'bb-holo',type:'bubble',name:'Hologram',price:380},
 {id:'morning',type:'sky',name:'Clear morning',price:0},{id:'sunset',type:'sky',name:'Sunset soda',price:220},{id:'aurora',type:'sky',name:'Aurora night',price:600}];
const byId=new Map(ITEMS.map(i=>[i.id,i])),item=id=>byId.get(id);
const LOOK=['color','face','hat','prop','aura'],SLOTS=[...LOOK,'title','name','bubble','sky'];
const TIERS=[[0,'Drifter'],[60,'Regular'],[180,'Local'],[420,'Notable'],[850,'Icon'],[2000,'Legend']];
const ON0={title:'ti-new',name:'nm-plain',bubble:'bb-paper',sky:'morning',color:'color-sky',face:'face-smile',hat:'hat-none',prop:'prop-none',aura:'aura-none'};
const FREE=ITEMS.filter(i=>i.price===0).map(i=>i.id);
const fresh=()=>({dew:150,on:{...ON0},own:[...FREE],wins:{},plays:{},flags:{},given:0,war:{},faction:'',day:{d:'',dew:0}});
const totalWins=s=>Object.values(s.wins).reduce((a,b)=>a+b,0);
const standing=s=>s.own.reduce((n,id)=>n+(item(id)?.earn?100:Math.round((item(id)?.price||0)/2)),0)+s.given+totalWins(s)*10;
const lookOf=on=>Object.fromEntries(LOOK.map(k=>[k,(on[k]||'').split('-')[1]]));
const earned=s=>ITEMS.filter(i=>i.earn&&!s.own.includes(i.id)&&i.need(s));
const FACTIONS=['vowel','hard','silent','typo'];
const C={ITEMS,item,LOOK,SLOTS,TIERS,ON0,FREE,fresh,totalWins,standing,lookOf,earned,FACTIONS,TREAT:40,SHOUT:25};
if(typeof module!=='undefined'&&module.exports)module.exports=C;else root.CATALOG=C;
})(globalThis);

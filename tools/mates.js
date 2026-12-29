// Finds puzzles by playing sensible random games and searching each position. Every answer is proven, not guessed.
const {Chess}=require('../public/chess-rules.js');
const V={p:1,n:3,b:3,r:5,q:9,k:0},fs=require('fs');const one=[],two=[],seen=new Set;
// Start from the puzzles already found, so running this again only adds more.
try{const w={window:{}};require('vm').runInNewContext(fs.readFileSync(require('path').join(__dirname,'../public/mates.js'),'utf8'),w);one.push(...w.window.MATES.one);two.push(...w.window.MATES.two);for(const x of[...one,...two])seen.add(x[0].split(' ')[0])}catch{}
const end=Date.now()+(+process.argv[2]||240)*1000;
const mates=g=>g.moves().filter(m=>m.endsWith('#'));
function two1(g){ // first moves that force mate next move, whatever the reply
 const out=[];for(const m of g.moves().sort((a,b)=>b.includes('+')-a.includes('+'))){if(Date.now()>end)return null;g.move(m);const r=g.moves();let ok=r.length>0;for(const q of r){g.move(q);const z=g.moves().some(x=>x.endsWith('#'));g.undo();if(!z){ok=false;break}}g.undo();if(ok){out.push(m);if(out.length>1)return out}}return out}
while(Date.now()<end&&(one.length<80||two.length<40)){const g=new Chess;let back='';for(let i=0;i<90&&Date.now()<end&&!g.game_over();i++){const ms=g.moves({verbose:true});
  if(g.turn()==='w'&&i>14){const mt=mates(g);if(mt.length===1&&one.length<80){const f=g.fen(),k=f.split(' ')[0];if(!seen.has(k)){seen.add(k);one.push([f,mt[0]])}}
   // One full move before a mate is the best place to look for a forced one.
   if(mt.length&&back&&two.length<40){const h=new Chess(back),t=two1(h);if(t&&t.length===1&&!seen.has(back.split(' ')[0])){seen.add(back.split(' ')[0]);two.push([back,t[0]])}}back=mt.length?'':g.fen()}
  // white plays greedy, black plays loosely, so white often gets a real attack
  ms.forEach(m=>{g.move(m);m.s=(m.captured?V[m.captured]*10:0)+(g.in_check()?6:0)+Math.random()*(g.turn()==='b'?7:16)-(g.moves({verbose:true}).some(r=>r.to===m.to)?V[m.piece]*(g.turn()==='b'?9:4):0)+(m.promotion?80:0)+(i<12&&'nb'.includes(m.piece)?4:0);g.undo()});ms.sort((a,b)=>b.s-a.s);g.move(ms[0])}}
const pcs=f=>f.split(' ')[0].replace(/[\d/]/g,'').length;one.sort((a,b)=>pcs(a[0])-pcs(b[0]));two.sort((a,b)=>pcs(a[0])-pcs(b[0]));
fs.writeFileSync(require('path').join(__dirname,'../public/mates.js'),'// Chess puzzles, white to move: [position, the only answer]. Checked by search in tools/mates.js.\nwindow.MATES='+JSON.stringify({one,two})+';\n');console.log(one.length,two.length);

// Ballpark: estimation. Score is how many times off you were, so 1x is perfect.
{
// [question, unit, answer, napkin math]
const Q=[
['How many heartbeats are in an 80-year life, at 70 beats a minute?','beats',2943360000,'70 × 60 × 24 is about 100,000 a day. Times 29,220 days.'],
['How many ping-pong balls would fill an Olympic pool?','balls',47700000,'The pool holds 2.5 million liters. Balls fill about 64% of the space at 33.5 mL each.'],
['Fold a sheet of paper in half 42 times. How thick is it, in kilometers?','km',439805,'0.1 mm doubled 42 times is 0.1 × 4.4 trillion mm. That is past the Moon.'],
['How many ways can six 2×4 LEGO bricks of one color fit together?','ways',915103765,'Counted by computer. The often-quoted older figure, 102,981,500, only counted towers six high.'],
['How many different five-card poker hands are there?','hands',2598960,'52 × 51 × 50 × 49 × 48, divided by 120 orders.'],
['How far away is the Moon, in kilometers?','km',384400,'Light takes about 1.28 seconds at 300,000 km a second.'],
['How far away is the Sun, in kilometers?','km',149600000,'Light takes a bit over 8 minutes at 300,000 km a second.'],
['How many days are in one billion seconds?','days',11574,'86,400 seconds a day. It comes to almost 32 years.'],
['100 people all shake hands with each other once. How many handshakes?','handshakes',4950,'100 × 99, divided by 2 because each shake is shared.'],
['How many steps go to the top of the Eiffel Tower?','steps',1665,'About 300 m tall at roughly 18 cm a step.'],
['How many rivets hold the Eiffel Tower together?','rivets',2500000,'About 18,000 iron parts, with well over 100 rivets each.'],
['How many liters of water are in an Olympic pool?','liters',2500000,'50 m × 25 m × 2 m is 2,500 cubic meters.'],
['How long is the Great Wall of China, counting every branch, in kilometers?','km',21196,'The official 2012 survey counted all dynasties, walls and trenches.'],
['How deep is the deepest point in the ocean, in meters?','m',10935,'Everest is 8,849 m, and it would fit inside with room to spare.'],
['How tall is Mount Everest, in meters?','m',8849,'Airliners cruise at 10,000 to 12,000 m, just above it.'],
['How many years ago did the big dinosaurs die out?','years',66000000,'The impact layer is dated to about 66 million years ago.'],
['How old is the Earth, in years?','years',4540000000,'Dated from meteorites and the oldest minerals.'],
['How many breaths do you take in a day, at 16 a minute?','breaths',23040,'16 × 60 × 24.'],
['How many hairs are on a typical human head?','hairs',100000,'Roughly 150 per square cm across 650 square cm.'],
['How many bones are in a giraffe\'s neck?','bones',7,'Same as you. They are just very long.'],
['How many people have walked on the Moon?','people',12,'Six landings, two walkers each.'],
['How many squares of every size are on a chessboard?','squares',204,'64 + 49 + 36 + 25 + 16 + 9 + 4 + 1.'],
['How many pennies weigh one metric ton?','pennies',400000,'A US penny is 2.5 g. A million grams divided by 2.5.'],
['What does one million dollars in $1 bills weigh, in kilograms?','kg',1000,'Each bill weighs about a gram.'],
['How many soda cans would fill a 150-liter bathtub?','cans',423,'355 mL a can, so not quite three cans per liter.'],
['How fast does the space station move, in km per hour?','km/h',27600,'Around a 42,000 km orbit every hour and a half.'],
['How many seconds does sunlight take to reach Earth?','seconds',499,'150 million km at 300,000 km a second.'],
['How long is the Nile, in kilometers?','km',6650,'About a sixth of the way around the planet.'],
['How far is it around the Earth at the equator, in kilometers?','km',40075,'The meter was once defined so pole to equator was 10,000 km.'],
['How big is the Sahara, in square kilometers?','sq km',9200000,'About the size of the United States.'],
['How hot is the center of the Sun, in Celsius?','°C',15000000,'The surface is only about 5,500.'],
['How tall is the Burj Khalifa, in meters?','m',828,'163 floors at roughly 4 m, then a very long spire.'],
['How long was the Titanic, in feet?','feet',882,'Nearly three American football fields.'],
['How many minutes are in a year?','minutes',525600,'60 × 24 × 365. There is a famous song about it.'],
['How many words are in the original US Constitution, signatures included?','words',4543,'About nine pages of modern typing.'],
['How many square feet is an American football field, end zones included?','sq ft',57600,'360 feet by 160 feet.'],
['How many days are in an 80-year life?','days',29220,'365.25 × 80.'],
['How fast is light, in km per hour?','km/h',1079252849,'300,000 km a second, times 3,600.'],
['How tall was the Saturn V Moon rocket, in feet?','feet',363,'About a 36-story building.'],
['How many grams of water are in a 10-gallon aquarium?','grams',37854,'3.785 liters a gallon, and a liter weighs 1,000 g.']];
const fmt=n=>n>=1e12?(n/1e12).toPrecision(3)+' trillion':n>=1e9?(+(n/1e9).toPrecision(3))+' billion':n>=1e6?(+(n/1e6).toPrecision(4))+' million':(+n.toPrecision(6)).toLocaleString('en-US');
const parse=s=>{const m=s.toLowerCase().replace(/[, ]/g,'').match(/^(\d*\.?\d+)(k|thousand|m|mil|million|b|bn|billion|t|trillion)?$/);return m?+m[1]*({k:1e3,t:1e12,m:1e6,b:1e9}[({thousand:'k'}[m[2]]||m[2]||' ')[0]]||1):NaN};
const off=(g,a)=>Math.max(g/a,a/g),show=x=>x>=1000?'1,000×+':(x<10?x.toFixed(2):x.toFixed(0))+'×';
// Calculator: digits, + - * / and brackets only, parsed by hand (no eval).
function calc(s){let i=0;s=s.replace(/[, ]/g,'').replace(/×/g,'*').replace(/÷/g,'/');const num=()=>{if(s[i]==='('){i++;const v=add();if(s[i++]!==')')throw 0;return v}if(s[i]==='-'){i++;return-num()}const m=/^\d*\.?\d+/.exec(s.slice(i));if(!m)throw 0;i+=m[0].length;return+m[0]},mul=()=>{let v=num();while('*/'.includes(s[i]||' ')){const o=s[i++],n=num();v=o==='*'?v*n:v/n}return v},add=()=>{let v=mul();while('+-'.includes(s[i]||' ')){const o=s[i++],n=mul();v=o==='+'?v+n:v-n}return v};try{const v=add();return i===s.length&&isFinite(v)?v:NaN}catch{return NaN}}
Sky.register({id:'park',name:'Ballpark',blurb:'Guess numbers nobody knows.',about:'Three questions you cannot possibly know the answer to. You are scored on how many times off you are: 1× is perfect, 2× means double or half. Average all three, and lower is better.',
art:`<svg viewBox="0 0 300 140" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="ba" x2="0" y2="1"><stop stop-color="#7fe9d8"/><stop offset="1" stop-color="#0a7f9c"/></linearGradient></defs><path fill="url(#ba)" d="M0 0h300v140H0z"/><path d="M20 104h260" stroke="#fff" stroke-width="6" stroke-linecap="round"/>${[0,1,2,3,4].map(i=>`<path d="M${36+i*57} 92v24" stroke="#fff" stroke-width="5" stroke-linecap="round"/>`).join('')}<g font-family="M PLUS Rounded 1c,sans-serif" font-weight="800" fill="#fff" text-anchor="middle"><text x="96" y="78" font-size="52">?</text><text x="204" y="66" font-size="30">4,950</text></g><path d="M204 74l-12 14h24z" fill="#ffc533"/></svg>`,
modes:[{id:'pve',name:'Beat the ballpark',blurb:'Three questions. Average under 4× to win.'},{id:'pvp',name:'Guess-off',blurb:'Same three questions as a bot. Closer average wins.'}],
start(el,mode,api){const vs=mode==='pvp',foe=vs?api.bot():null,qs=[];while(qs.length<3){const q=api.pick(Q);if(!qs.includes(q))qs.push(q)}
 let n=0,mine=[],theirs=[];const avg=a=>a.reduce((x,y)=>x+Math.min(y,50),0)/a.length;
 const dots=()=>`<div class="seats"><div class="seat on">${api.buddy(api.me())}<div><b>You</b>${mine.length?'Average '+show(avg(mine)):'No guesses yet'}</div></div>${vs?`<div class="seat">${api.buddy(foe)}<div><b>${api.esc(foe.name)}</b>${theirs.length?'Average '+show(avg(theirs)):'Thinking'}</div></div>`:`<div class="seat"><div><b>Target</b>Average under 4×</div></div>`}</div>`;
 function ask(){const q=qs[n];el.innerHTML=dots()+`<div class="panel park"><small>Question ${n+1} of 3</small><h2>${q[0]}</h2><form class="ans"><input class="field" id="pg" inputmode="decimal" autocomplete="off" placeholder="Try 4500, 30k or 2 million" aria-label="Your guess in ${q[1]}"><span>${q[1]}</span><button class="gl green">Lock it in</button></form><p class="note" id="pe" aria-live="polite"></p><label class="calc">Scratch math<input class="field" id="pc" autocomplete="off" placeholder="70 * 60 * 24"><output id="po"></output></label></div>`;
  const g=el.querySelector('#pg'),o=el.querySelector('#po'),er=el.querySelector('#pe');g.focus();g.oninput=()=>{const v=parse(g.value);er.textContent=g.value&&v>0?fmt(v)+' '+q[1]:''};el.querySelector('#pc').oninput=e=>{const v=calc(e.target.value);o.textContent=isNaN(v)?'':'= '+fmt(v)};
  el.querySelector('form').onsubmit=e=>{e.preventDefault();const v=parse(g.value);if(!(v>0))return er.textContent='Enter a number above zero.';reveal(v)}}
 function reveal(v){const q=qs[n],a=q[2],x=off(v,a);mine.push(x);let b;if(vs){b=a*10**((Math.random()+Math.random()-1)*1.1);b=+b.toPrecision(2);theirs.push(off(b,a))}
  const pos=g=>50+Math.max(-1,Math.min(1,Math.log10(g/a)/3))*46;api.sfx(x<2?'good':x<5?'coin':'bad');
  el.innerHTML=dots()+`<div class="panel park"><small>${q[0]}</small><h2>${fmt(a)} ${q[1]}</h2><div class="line"><i class="mid"></i>${[-3,-2,-1,1,2,3].map(k=>`<u style="left:${50+k/3*46}%">${k<0?'÷':'×'}${10**Math.abs(k)}</u>`).join('')}<div class="pin" style="left:${pos(v)}%">${api.buddy(api.me(),x<3?'yay':x>20?'sad':'')}</div>${vs?`<div class="pin foe" style="left:${pos(b)}%">${api.buddy(foe)}</div>`:''}</div>
  <p class="big num">${show(x)}</p><p>You said ${fmt(v)}. ${x<1.05?'Outrageous. Dead on.':x<2?'Right in the ballpark.':x<5?'Same neighborhood.':v>a?'Too high by a lot.':'Too low by a lot.'}${vs?` ${api.esc(foe.name)} said ${fmt(b)}.`:''}</p><p class="napkin">${q[3]}</p><button class="gl green" id="nx">${n<2?'Next question':'See the result'}</button></div>`;
  const nx=el.querySelector('#nx');nx.focus();nx.onclick=()=>{if(++n<3)return ask();const m=avg(mine),t=vs?avg(theirs):4,w=m<t;api.finish({won:w,dew:w?(m<2?90:65):18,flag:m<2?'park':'',line:vs?`Your average was ${show(m)}. ${foe.name} averaged ${show(t)}.`:`Your average was ${show(m)}.`})}}
 ask();return()=>{}}});
window.BALLPARK_TEST={parse,calc,fmt};
}

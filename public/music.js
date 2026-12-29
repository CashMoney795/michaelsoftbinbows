// Lobby music, composed on the fly so there is nothing to download. Each theme has its own mood.
{
const MOODS={ // bars of chords (semitones from A3), tempo, lead sound
 day:{t:92,ch:[[0,4,7,11],[-3,0,4,7],[5,9,12,16],[7,11,14,17]],lead:'sine'},
 soft:{t:76,ch:[[0,3,7,10],[-4,0,3,7],[-2,2,5,9],[-5,-2,2,5]],lead:'triangle'},
 night:{t:84,ch:[[-3,0,4,7],[-7,-3,0,4],[0,4,7,11],[-5,-1,2,5]],lead:'square'}};
const FOR={sunset:'soft',aurora:'night','th-snow':'soft','th-reef':'soft','th-metro':'night','th-space':'night'};
let ac,out,on=false,step=0,next=0,timer=0,mood=MOODS.day;const hz=n=>220*2**(n/12);
function note(f,at,len,type,vol,cut=2400){const o=ac.createOscillator(),g=ac.createGain(),l=ac.createBiquadFilter();l.type='lowpass';l.frequency.value=cut;o.type=type;o.frequency.value=f;g.gain.setValueAtTime(0,at);g.gain.linearRampToValueAtTime(vol,at+Math.min(.12,len/4));g.gain.exponentialRampToValueAtTime(.0004,at+len);o.connect(l).connect(g).connect(out);o.start(at);o.stop(at+len+.05)}
function tick(){const beat=60/mood.t/2;while(next<ac.currentTime+.4){const bar=(step/8|0)%mood.ch.length,c=mood.ch[bar],k=step%8;
  if(k===0){c.forEach(n=>note(hz(n),next,beat*8.4,'sine',.035));note(hz(c[0]-12),next,beat*4,'triangle',.07,500)}if(k===4)note(hz(c[0]-12),next,beat*3,'triangle',.05,500);
  if([0,3,5,6].includes(k)?Math.random()<.75:Math.random()<.3){const n=c[Math.random()*c.length|0]+12*(Math.random()<.35?2:1);note(hz(n),next,beat*2.2,mood.lead,mood.lead==='square'?.009:.026,1800);note(hz(n),next+beat*1.5,beat*2,mood.lead,mood.lead==='square'?.003:.009,1200)}
  if(k%2===1)note(5200+Math.random()*900,next,.05,'square',.0022,9000);step++;next+=beat}}
window.Music={get on(){return on},theme(s){mood=MOODS[FOR[s]||'day']},toggle(v=!on){if(v===on)return;on=v;if(on){ac=ac||new AudioContext();ac.resume();if(!out){out=ac.createGain();out.connect(ac.destination)}out.gain.setTargetAtTime(.8,ac.currentTime,.4);next=ac.currentTime+.08;timer=setInterval(tick,120)}else{clearInterval(timer);out?.gain.setTargetAtTime(0,ac.currentTime,.15)}}};
document.addEventListener('visibilitychange',()=>{if(!ac||!on)return;if(document.hidden){clearInterval(timer);ac.suspend()}else{ac.resume();next=ac.currentTime+.08;timer=setInterval(tick,120)}});
}

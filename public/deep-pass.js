// Pass the urchin: the rules, with no drawing in them. The server runs it for friends, the page runs it against rivals.
(root=>{
const HEARTS=3,METER=250;
// Players sit in a ring. Whoever holds the urchin when it pops loses a heart. A good answer passes it on.
class Pass{constructor(names,qs,{ask=()=>{},on=()=>{},quick=1,rnd=Math.random}={}){this.p=names.map(()=>({h:HEARTS,m:0,last:null,out:false}));this.qs=qs;this.k=-1;this.at=0;this.on=on;this.ask=ask;this.q=quick;this.rnd=rnd;this.turn=rnd()*names.length|0;this.said=new Map;this.phase='wait';this.round=0}
 get left(){return this.p.filter(x=>!x.out)}
 start(){this.next(1500)}
 // The time it pops is never sent to anyone.
 next(ms){clearTimeout(this.tm);this.phase='ready';this.k=(this.k+1)%this.qs.length;this.said.clear();this.p.forEach(x=>x.last=null);this.round++;this.emit();this.tm=setTimeout(()=>{this.phase='play';this.t0=Date.now();this.arm((12+this.rnd()*18)*1000*this.q);this.emit();this.ask(this.turn)},ms*this.q)}
 arm(ms){clearTimeout(this.tm);this.pop=Date.now()+ms;this.tm=setTimeout(()=>this.boom(),ms)}
 // r is a checked answer: {name,t,pts}. Returns why not, or nothing when it passed.
 say(i,r){if(this.phase!=='play'||i!==this.turn)return'Not your turn';if(this.said.has(r.name))return'Somebody already said that';this.said.set(r.name,i);const x=this.p[i];x.last={name:r.name,t:r.t,pts:r.pts};x.m+=r.pts;let up=false;if(x.m>=METER){x.m-=METER;if(x.h<HEARTS){x.h++;up=true}}
  const left=this.pop-Date.now(),low=8000*this.q;if(left<low)this.arm(low);this.turn=this.after(i);this.emit(up?{up:i}:{});this.ask(this.turn)}
 after(i){let j=i;do j=(j+1)%this.p.length;while(this.p[j].out);return j}
 boom(){if(this.phase!=='play')return;this.phase='boom';const i=this.turn,x=this.p[i];x.h--;if(x.h<=0)x.out=true;if(this.left.length<2)return this.end();this.turn=this.after(i);this.emit({hit:i});this.tm=setTimeout(()=>this.next(1800),3200*this.q)}
 // Somebody left the table.
 drop(i){const x=this.p[i];if(x.out||this.phase==='over')return;x.out=true;x.h=0;x.gone=true;if(this.left.length<2)return this.end();if(this.turn===i){this.turn=this.after(i);if(this.phase==='play'){const low=8000*this.q;if(this.pop-Date.now()<low)this.arm(low);this.emit();return this.ask(this.turn)}}this.emit()}
 end(){clearTimeout(this.tm);this.phase='over';this.win=this.p.findIndex(x=>!x.out);this.emit({hit:this.turn})}
 stop(){clearTimeout(this.tm);this.phase='over'}
 emit(x={}){this.on({...this.view(),...x})}
 view(){return{phase:this.phase,q:this.qs[this.k]?.q||'',round:this.round,turn:this.turn,p:this.p.map(x=>({...x})),said:[...this.said.keys()].slice(-6),count:this.said.size,win:this.win??-1,held:this.t0?Date.now()-this.t0:0}}}
const X={Pass,HEARTS,METER};if(typeof module!=='undefined'&&module.exports)module.exports=X;else root.DEEPPASS=X;
})(globalThis);

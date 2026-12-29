// Passwords, sessions and one-time links. Only hashes are stored, so a leaked database holds no usable password or login.
const c=require('crypto'),{promisify}=require('util'),scrypt=promisify(c.scrypt);
const P={N:32768,r:8,p:1,maxmem:64*1024*1024};let busy=0;const wait=[];
async function slot(f){if(busy>=3){if(wait.length>60)throw Object.assign(new Error('busy'),{status:503});await new Promise(r=>wait.push(r))}busy++;try{return await f()}finally{busy--;wait.shift()?.()}}
const hash=pw=>slot(async()=>{const s=c.randomBytes(16);return`s1$${s.toString('base64url')}$${(await scrypt(pw.normalize('NFKC'),s,32,P)).toString('base64url')}`});
const DUMMY='s1$AAAAAAAAAAAAAAAAAAAAAA$AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA';
const verify=(pw,h)=>slot(async()=>{const[,s,k]=(h||DUMMY).split('$'),a=await scrypt(String(pw).normalize('NFKC'),Buffer.from(s,'base64url'),32,P),b=Buffer.from(k,'base64url');return a.length===b.length&&c.timingSafeEqual(a,b)&&!!h});
const token=()=>c.randomBytes(32).toString('base64url'),sha=t=>c.createHash('sha256').update(String(t)).digest('hex');
const same=(a,b)=>c.timingSafeEqual(Buffer.from(sha(a)),Buffer.from(sha(b)));
// Simple counter: at most n tries per window for each key.
class Limit{constructor(n,ms){this.n=n;this.ms=ms;this.m=new Map;setInterval(()=>{const t=Date.now();for(const[k,v]of this.m)if(v.t<t)this.m.delete(k)},6e4).unref()}hit(k){const t=Date.now();let v=this.m.get(k);if(!v||v.t<t)this.m.set(k,v={n:0,t:t+this.ms});return++v.n<=this.n}clear(k){this.m.delete(k)}}
module.exports={hash,verify,token,sha,same,Limit,id:()=>c.randomBytes(9).toString('base64url')};

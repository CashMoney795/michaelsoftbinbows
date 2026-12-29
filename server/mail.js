// Email through Resend. With no key set, messages are printed to the server log instead (handy on your own computer).
const on=()=>!!process.env.RESEND_API_KEY;
async function send(to,subject,text){if(!on()){if(process.env.NODE_ENV!=='production')console.log(`[mail to ${to}] ${subject}\n${text}\n`);module.exports.last={to,subject,text};return false}
 try{const r=await fetch('https://api.resend.com/emails',{method:'POST',headers:{Authorization:'Bearer '+process.env.RESEND_API_KEY,'Content-Type':'application/json'},body:JSON.stringify({from:process.env.MAIL_FROM,to:[to],subject,text}),signal:AbortSignal.timeout(10000)});if(!r.ok)console.error('mail failed',r.status,(await r.text()).slice(0,300));return r.ok}catch(e){console.error('mail failed',e.message);return false}}
module.exports={send,on,last:null};

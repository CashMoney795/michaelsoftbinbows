// Chat filter. Slurs and threats are refused outright, swearing is starred, and personal details are removed.
const fold=s=>s.normalize('NFKD').replace(/[\u0300-\u036f\u200b-\u200f\u2060\ufeff]/g,'').toLowerCase().replace(/[@4]/g,'a').replace(/3/g,'e').replace(/[1!|]/g,'i').replace(/0/g,'o').replace(/[$5]/g,'s').replace(/7/g,'t');
const rep=w=>[...w].map(c=>c+'+').join('[^a-z]{0,2}');
const word=(w,tail='')=>new RegExp(`(^|[^a-z])${rep(w)}${tail}(?![a-z])`,'g');
const REFUSE=[word('nigger','s*'),word('nigga','[sh]*'),word('faggot','s*'),word('fag','s*'),word('retard','(s|ed)*'),word('tranny'),word('trannies'),word('kike','s*'),word('spic','s*'),word('chink','s*'),word('wetback','s*'),word('coon','s*'),word('kys'),/k+i+l+l+ +(yo)?u+r+ *s+e+l+f+/g,/(send|show|trade) +(me +)?(your +)?(nudes?|pics of you)/g];
const STAR=[word('fuck','[a-z]*'),word('motherfuck','[a-z]*'),word('shit','(s|ty|ter|head|heads|hole|post|posting|ting|face|show)?'),word('bullshit','[a-z]*'),word('bitch','[a-z]*'),word('cunt','s*'),word('asshole','s*'),word('dick','(s|head|heads)*'),word('pussy'),word('cock','s*'),word('whore','s*'),word('slut','[a-z]*'),word('bastard','s*'),word('porn','[a-z]*')];
const PRIV=[/\b(?:https?:\/\/|www\.)\S+/gi,/\b[a-z0-9-]+\.(?:com|net|org|gg|io|co|me|tv|xyz|link|app|dev|info|ru)\b\S*/gi,/[\w.+-]+@[\w-]+\.\w+/g,/(?:\+?\d[\s().-]*){9,}\d/g,/\b(?:snap(?:chat)?|insta(?:gram)?|discord|telegram|whatsapp|kik)\s*(?:is|:|=|-|@)\s*@?[\w.#]{3,}/gi,/\b\d{1,5}\s+\w+\s+(?:street|st|avenue|ave|road|rd|lane|ln|drive|dr|court|ct|boulevard|blvd)\b/gi];
function star(raw){ // fold() keeps one output letter per input letter only for plain text, so fall back to whole words
 return raw.split(/(\s+)/).map(w=>{const f=' '+fold(w)+' ';return STAR.some(r=>(r.lastIndex=0,r.test(f)))?'*'.repeat([...w].length):w}).join('').replace(/(?:(?<![^\s])\S[\s._-]+){2,}\S(?!\S)/g,q=>{const f=' '+fold(q)+' ';return STAR.some(r=>(r.lastIndex=0,r.test(f)))?'****':q})}
function check(text){let t=String(text).replace(/[\u0000-\u001f\u007f\u202a-\u202e\u2066-\u2069]/g,' ').replace(/\s+/g,' ').trim();t=[...t].slice(0,140).join('');if(!t)return{ok:false,why:''};
 const f=' '+fold(t)+' ';if(REFUSE.some(r=>(r.lastIndex=0,r.test(f))))return{ok:false,why:'That message breaks the lobby rules, so it was not sent.',strike:true};
 let priv=false;for(const r of PRIV)t=t.replace(r,()=>{priv=true;return'(removed)'});
 t=star(t).replace(/(.)\1{7,}/gu,'$1$1$1$1');if(t.length>12&&t===t.toUpperCase()&&/[A-Z]{8}/.test(t.replace(/\W/g,'')))t=t[0]+t.slice(1).toLowerCase();
 return{ok:true,text:t,priv}}
const RESERVED=/^(admin|test_bot|testbot|administrator|moderator|mod|staff|system|skylobby|support|owner|marlowe|dj_puddle|wren|toastghost|ozzie|gil|bubba|doug)$/i;
function name(n){if(!/^[A-Za-z0-9_]{3,16}$/.test(n))return'Use 3 to 16 letters, numbers or underscores';if(RESERVED.test(n))return'That name is taken';const f=fold(n).replace(/[^a-z]/g,''),bad=['nigger','nigga','faggot','retard','tranny','kike','fuck','shit','bitch','cunt','whore','slut','porn','pussy','rapist','hitler','penis'];return bad.some(b=>f.replace(/(.)\1+/g,'$1').includes(b.replace(/(.)\1+/g,'$1')))?'Pick a different name':''}
module.exports={check,name,fold};

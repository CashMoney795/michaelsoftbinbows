// Storage: one SQLite file on a permanent disk.
const {DatabaseSync}=require('node:sqlite'),fs=require('fs'),path=require('path');
function open(dir){let file=':memory:';if(dir!==':memory:'){fs.mkdirSync(dir,{recursive:true});file=path.join(dir,'skylobby.db')}
const db=new DatabaseSync(file);
db.exec(`PRAGMA journal_mode=WAL;PRAGMA foreign_keys=ON;PRAGMA busy_timeout=4000;
CREATE TABLE IF NOT EXISTS users(id TEXT PRIMARY KEY,email TEXT UNIQUE NOT NULL,name TEXT NOT NULL,name_key TEXT UNIQUE NOT NULL,pw TEXT NOT NULL,role TEXT NOT NULL DEFAULT 'player',verified INTEGER NOT NULL DEFAULT 0,created INTEGER NOT NULL,seen INTEGER NOT NULL DEFAULT 0,muted INTEGER NOT NULL DEFAULT 0,banned INTEGER NOT NULL DEFAULT 0,reason TEXT NOT NULL DEFAULT '',state TEXT NOT NULL,blocks TEXT NOT NULL DEFAULT '[]',pts INTEGER NOT NULL DEFAULT 0);
CREATE INDEX IF NOT EXISTS users_pts ON users(pts DESC);
CREATE TABLE IF NOT EXISTS sessions(hash TEXT PRIMARY KEY,uid TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,exp INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS tokens(hash TEXT PRIMARY KEY,uid TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,kind TEXT NOT NULL,exp INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS messages(id INTEGER PRIMARY KEY AUTOINCREMENT,uid TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,text TEXT NOT NULL,at INTEGER NOT NULL,hidden INTEGER NOT NULL DEFAULT 0);
CREATE INDEX IF NOT EXISTS messages_at ON messages(at);
CREATE TABLE IF NOT EXISTS reports(id INTEGER PRIMARY KEY AUTOINCREMENT,msg INTEGER,target TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,reporter TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,text TEXT NOT NULL,reason TEXT NOT NULL,at INTEGER NOT NULL,open INTEGER NOT NULL DEFAULT 1,UNIQUE(msg,reporter));
CREATE TABLE IF NOT EXISTS modlog(id INTEGER PRIMARY KEY AUTOINCREMENT,at INTEGER NOT NULL,mod TEXT NOT NULL,action TEXT NOT NULL,target TEXT NOT NULL,note TEXT NOT NULL DEFAULT '');
CREATE TABLE IF NOT EXISTS settings(k TEXT PRIMARY KEY,v TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS matches(id INTEGER PRIMARY KEY AUTOINCREMENT,game TEXT NOT NULL,a TEXT NOT NULL,b TEXT NOT NULL,winner TEXT NOT NULL,at INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS matches_at ON matches(at);
CREATE TABLE IF NOT EXISTS puzzles(day TEXT NOT NULL,game TEXT NOT NULL,uid TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,score INTEGER NOT NULL,at INTEGER NOT NULL,PRIMARY KEY(day,game,uid));
CREATE TABLE IF NOT EXISTS dives(day TEXT NOT NULL,uid TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,at INTEGER NOT NULL,ans TEXT NOT NULL,PRIMARY KEY(day,uid));
CREATE TABLE IF NOT EXISTS misses(p TEXT NOT NULL,a TEXT NOT NULL,n INTEGER NOT NULL,PRIMARY KEY(p,a));`);
// Columns added after launch. Old rows get the default.
for(const[c,t]of[['dev','INTEGER NOT NULL DEFAULT 0'],['alt',"TEXT NOT NULL DEFAULT ''"]])if(!db.prepare('PRAGMA table_info(users)').all().some(r=>r.name===c))db.exec(`ALTER TABLE users ADD COLUMN ${c} ${t}`);
const cache=new Map,q=s=>{let p=cache.get(s);if(!p)cache.set(s,p=db.prepare(s));return p};
const D={get:(s,...a)=>q(s).get(...a),all:(s,...a)=>q(s).all(...a),run:(s,...a)=>q(s).run(...a),
 tx(f){db.exec('BEGIN IMMEDIATE');try{const r=f();db.exec('COMMIT');return r}catch(e){db.exec('ROLLBACK');throw e}},
 setting:(k,d='')=>q('SELECT v FROM settings WHERE k=?').get(k)?.v??d,setSetting:(k,v)=>q('INSERT INTO settings VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v').run(k,String(v)),
 close:()=>db.close(),
 // Tidy up daily: old chat goes after 30 days unless a report on it is still open. A dated backup is kept for a week.
 tidy(){const n=Date.now();D.run('DELETE FROM sessions WHERE exp<?',n);D.run('DELETE FROM tokens WHERE exp<?',n);D.run('DELETE FROM messages WHERE at<? AND id NOT IN(SELECT msg FROM reports WHERE open=1 AND msg IS NOT NULL)',n-30*864e5);D.run('DELETE FROM reports WHERE open=0 AND at<?',n-90*864e5);D.run('DELETE FROM matches WHERE at<?',n-90*864e5);D.run('DELETE FROM puzzles WHERE at<?',n-30*864e5);D.run('DELETE FROM dives WHERE day<?',new Date(n-30*864e5).toISOString().slice(0,10));
  if(file===':memory:')return;const b=path.join(dir,'backups');fs.mkdirSync(b,{recursive:true});const f=path.join(b,new Date().toISOString().slice(0,10)+'.db');if(!fs.existsSync(f))db.exec(`VACUUM INTO '${f.replace(/'/g,"''")}'`);fs.readdirSync(b).sort().slice(0,-7).forEach(x=>fs.unlinkSync(path.join(b,x)))}};
return D}
module.exports=open;

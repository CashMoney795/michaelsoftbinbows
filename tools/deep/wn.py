# Reads WordNet's noun file into S (meanings) and I (words).
import re,glob,os
P=glob.glob(os.environ.get('DEEPDB','/tmp/db')+'/x-wordnet*/package/dict/data.noun')[0]
S={}
for l in open(P):
    if l[0]==' ':continue
    b=l.split('|')[0].split();o=b[0];n=int(b[3],16);w=[b[4+2*i].replace('_',' ') for i in range(n)];i=4+2*n;k=int(b[i]);pt=[b[i+1+4*j:i+5+4*j] for j in range(k)]
    S[o]=(w,[p[1] for p in pt if p[0]in('~','~i')and p[2]=='n'],l.split('|')[1].strip())
I={}
for o,(w,_,_) in S.items():
    for x in w:I.setdefault(x.lower(),[]).append(o)
def hypo(o,depth=99):
    out={};st=[(c,1)for c in S[o][1]];seen=set()
    while st:
        c,d=st.pop()
        if c in seen:continue
        seen.add(c);out[c]=S[c][0]
        if d<depth:st+=[(q,d+1)for q in S[c][1]]
    return out
def find(word,pat=''):
    return [o for o in I.get(word,[]) if re.search(pat,S[o][2])]

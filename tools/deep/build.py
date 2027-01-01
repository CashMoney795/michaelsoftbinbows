# Builds server/deep-db.json, the Deep Cuts answer database.
# Sources: lists.txt (ranked by hand), the first 30 lists in public/deep-data.js, WordNet (Princeton licence),
# dariusk/corpora (CC0), GeoNames (CC BY 4.0), wordfreq (word popularity). See SOURCES.md.
import json,re,glob,os,subprocess,unicodedata,sys,hashlib
DB=os.environ.get('DEEPDB','/tmp/db');HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
from wn import S,I,hypo,find
from wordfreq import zipf_frequency as Z,top_n_list
C=lambda f:json.load(open(f'{DB}/corp/data/{f}.json'))
def fold(s):return unicodedata.normalize('NFD',s.replace('ø','o').replace('ł','l').replace('đ','d').replace('æ','ae').replace('œ','oe').replace('ß','ss').replace('ð','d').replace('þ','th').replace('ı','i')).encode('ascii','ignore').decode()
def clean(s):return re.sub(r' +',' ',re.sub(r"[^a-z0-9+#& ]",'',re.sub(r"[-/–_.]",' ',fold(s).lower()).replace("'",''))).strip()
def key(s):return clean(s).replace(' ','')
# Words that must never show up on a list for teenagers.
# (the list itself comes from the better-profanity package, so it is not kept in this repository)
FINE=set(open(f'{HERE}/fine.txt').read().split())
BAD={w.strip()for w in open(DB+'/bp/better_profanity/profanity_wordlist.txt')if' 'not in w.strip()and'*'not in w}|set(json.load(open(DB+'/corp/data/words/expletives.json'))['expletives'])|set('marihuana prostitution pissed fecal obscene negro negroes squaw gypsy slave slaves concentration gestapo holocaust klansman rapist molester pedophile paedophile incest eunuch castrato harlot hooker prostitute courtesan strumpet gigolo pimp stripper bordello brothel condom viagra quaalude quaaludes heroin cocaine meth marijuana cannabis hashish crack bong opium ecstasy lsd coolie darky papoose halfbreed redskin injun wop dago cretin mongoloid spastic cripple lynch swastika fuehrer fuhrer fascist terrorist jihad noose masochist sadist fetish dildo cialis tosser wanker bugger sodomite pederast catamite onanist zoophile necrophile'.split())
BAD={re.sub('[^a-z]','',w)for w in BAD}-FINE-{''}
LONGBAD=tuple(w for w in BAD if len(w)>=5)
PHRASE={'moby dick','moby dick or the whale','philip k dick','dick van dyke','dick and jane','dick tracy'}
def ok(s,long=False):
    c=clean(s);w=c.split()
    if c in PHRASE:return True
    if re.search(r'\bsex(y|ier|iest|o|ing|ed|ist|less|es|appeal|ify|cam|ual\w*)?\b(?<!battle of the sexes)|strip ?tease|strip (club|poker|show)|sexmoan|sextro|sexorc|erotik|\borg(y|ies)\b|\blust\w*|boobies|\bvodka(?! sauce)|\bbong\b|topless|playboy|penthouse|hustler|escort girl|milf',c):return False
    if any(x.startswith(y)for x in w for y in LONGBAD):return False
    return bool(c) and len(c)<=(46 if long else 34) and len(w)<=(9 if long else 5) and not any(x in BAD or x.rstrip('s') in BAD for x in w) and not re.search(r'nigg|fuck|shit\b|cunt|rape(?!see)|whore|slut|porn|nazi|hitler|orgasm|penis|vagina|genital|phall|scrot|vulv|clitor|testic|\banus|faeces|negro\b|suicid|erotic|sexual',c)
wnn=lambda *a,d=99:[x for o in a for v in hypo(o,d).values() for x in ['='.join(v)]]
def W(word,pat='',d=99):
    f=find(word,pat);assert f,(word,pat);return wnn(f[0],d=d)
flat=lambda f,k:C(f)[k]
nm=lambda l,k='name':[x[k] for x in l]
import geonamescache;gc=geonamescache.GeonamesCache()
cities=sorted(gc.get_cities().values(),key=lambda c:-c['population'])
low=lambda s:s[:1].islower()
only_low=lambda l:[x for x in l if low(x)]
eg=C('mythology/egyptian_gods')['egyptian_gods'];ng=C('mythology/norse_gods')['norse_deities']
cheese=[x for x in C('foods/curds')['curds']]
def lang():
    import pycountry;return [l.name for l in pycountry.languages if hasattr(l,'alpha_2')and l.type=='L']+[x for x in W('natural language','',99)if' ' not in x.split('=')[0]]
capd=[c['capital']for c in gc.get_countries().values()if c['capital']]
MED=['treat','remedy']
EXTRA={
'animal':lambda:C('animals/common')['animals']+W('mammal','warm-blooded')+W('bird','warm-blooded egg')+W('reptile','cold-blooded vert')+W('amphibian','cold-blooded vert')+W('fish','cold-blooded aquatic',5)+W('insect','small air-breathing')+W('mollusk','')+W('crustacean','')+W('arachnid',''),
'mammal':lambda:W('mammal','warm-blooded'),
'dog':lambda:C('animals/dogs')['dogs']+nm(json.load(open(glob.glob(DB+'/x-dog*/package/dog-breeds.json')[0]))),
'catb':lambda:C('animals/cats')['cats'],'horseb':lambda:C('animals/horses')['horses']+C('animals/ponies')['ponies'],
'fish':lambda:W('fish','cold-blooded aquatic')+C('foods/fish')['fish'][:0],
'insect':lambda:W('insect','small air-breathing'),'reptile':lambda:W('reptile','cold-blooded vert'),
'flower':lambda:C('plants/flowers')['flowers']+W('flower','cultivated for its blooms'),
'vegetable':lambda:C('foods/vegetables')['vegetables']+W('vegetable','edible seeds or roots'),
'sauce':lambda:C('foods/condiments')['condiments']+W('sauce','')+W('condiment','',2)+W('dip','tasty mixture'),
'soup':lambda:W('soup','liquid food')+W('stew','food prepared'),
'dessert':lambda:W('dessert','')+C('foods/breads_and_pastries')['pastries']+W('pastry','')+W('cake','baked goods')+W('cookie','small flat'),
'sandwich':lambda:nm(C('foods/sandwiches')['sandwiches'])+W('sandwich',''),
'candy':lambda:W('candy','rich sweet'),'drink':lambda:W('fruit juice','')+W('soft drink','')+W('coffee','beverage')+[x for x in W('tea','beverage')],
'kitchen':lambda:W('kitchen utensil','')+W('kitchen appliance','')+C('technology/appliances')['appliances'][:0],
'furniture':lambda:W('furniture','furnishings'),'clothing':lambda:C('objects/clothing')['clothes']+only_low(W('garment','')),
'hat':lambda:W('hat','headdress')+W('cap','tight-fitting headdress')+W('helmet','protective headgear'),'shoe':lambda:W('shoe','footwear shaped')+W('boot','footwear that covers')+W('footwear','',2),
'tool':lambda:W('tool','implement used in the practice')+W('hand tool',''),'vehicle':lambda:W('vehicle','conveyance'),
'occupation':lambda:C('humans/occupations')['occupations']+C('humans/obsolete-occupations')['occupations'],
'sport':lambda:C('sports/sports')['sports'],
'instrument':lambda:C('music/instruments')['instruments']+W('musical instrument',''),'genre':lambda:C('music/genres')['genres'],
'myth':lambda:C('mythology/monsters')['names']+C('mythology/greek_monsters')['greek_monsters']+W('mythical creature',''),
'greekg':lambda:C('mythology/greek_gods')['greek_gods']+C('mythology/greek_titans')['greek_titans'],
'norseg':lambda:list(eg)+[x for v in ng.values()for x in v],
'capital':lambda:capd,'country':lambda:nm(gc.get_countries().values()),
'river':lambda:nm(C('geography/rivers')['rivers'])+[x for o in find('river','large natural stream') for i in S[o][1] for x in []]+[x for v in inst('river','large natural stream')for x in v],
'island':lambda:[x for v in inst('island','land mass')for x in v]+W('island','land mass'),
'mountain':lambda:[x for w,p in[('mountain peak',''),('mountain','land mass'),('volcano','mountain formed'),('range','series of hills')]for v in inst(w,p)for x in v],
'language':lang,'color':lambda:[x['name']for x in C('colors/wikipedia')if len(x['name'].split())<4 and'('not in x['name']]+[x['color']for x in C('colors/crayola')['colors']],
'car':lambda:C('corporations/cars')['cars'],'scientist':lambda:C('humans/scientists')['scientists'],
'dino':lambda:C('animals/dinosaurs')['dinosaurs'],'fruit':lambda:C('foods/fruits')['fruits']+W('edible fruit',''),
'cheese':lambda:cheese+W('cheese','solid food'),'tree':lambda:W('tree','tall perennial'),
'bird':lambda:[re.sub(r' \(.*','',m)for f in C('animals/birds_north_america')['birds']for m in f['members']]+W('bird','warm-blooded egg'),
'gem':lambda:C('materials/gemstones')['gemstones']+W('gem','crystalline rock'),'dance':lambda:W('dance','artistic form')+W('dancing','')+W('social dancing','')+W('dance music','',0*1+1)[:0],
'spice':lambda:sum((C('foods/herbs_n_spices')[k]for k in('herbs','spices','mixtures')),[])+W('herb','aromatic potherb')+W('spice','pungent'),
'fabric':lambda:C('materials/fabrics')['fabrics']+W('fabric','artifact made by weaving'),'cardgame':lambda:W('card game',''),
'pasta':lambda:W('pasta','shaped and dried dough'),'bone':lambda:W('bone','rigid connective'),
'code':lambda:C('technology/programming_languages'),'bread':lambda:C('foods/breads_and_pastries')['breads']+W('bread','food made from dough'),
'shark':lambda:W('shark','elongate'),'constellation':lambda:[x for v in inst('constellation','configuration of stars')for x in v],
'seax':lambda:nm(C('geography/oceans')['seas'])+nm(C('geography/oceans')['oceans']),
'currency':lambda:W('monetary unit','')and W('monetary unit','',2),
'city':lambda:[c['name']for c in cities],'pokemon':lambda:json.load(open(DB+'/pk/package/data/en.json')),
'boardgame':lambda:[re.sub(r' \(.*','',x)for x in C('games/board_games')['games']]+W('board game',''),
'weapon':lambda:sum(C('objects/premodern_weapons')['data'].values(),[])+W('weapon','any instrument'),
'subject':lambda:C('books/academic_subjects')['subjects'],'dinox':lambda:[],
'element2':lambda:nm(C('science/elements')['elements']),
}
RAWI={}
for l in open(glob.glob(DB+'/x-wordnet*/package/dict/data.noun')[0]):
    if l[0]==' ':continue
    b=l.split('|')[0].split();n=int(b[3],16);i=4+2*n;k=int(b[i])
    for j in range(k):
        if b[i+1+4*j]=='~i':RAWI.setdefault(b[0],[]).append(b[i+2+4*j])
def inst(word,pat):
    f=find(word,pat);assert f,(word,pat);o=f[0]
    return[S[c][0]for s in[o]+list(hypo(o))for c in RAWI.get(s,[])]
# old list -> set
OLD={'Name a country with no coastline':'nocoast','Name a chemical element':'element2','Name a dinosaur':'dino','Name a type of pasta':'pasta','Name a musical instrument':'instrument','Name a bone in the human body':'bone','Name a Shakespeare play':'shakes','Name a Greek god or goddess':'greekg','Name an African country':'africa','Name a dog breed':'dog','Name a currency':'currency','Name an ocean or sea':'seax','Name a programming language':'code','Name a moon in our solar system':'moonx','Name an Olympic sport, summer or winter':'olympic','Name a mammal that lives in water':'watermammal','Name a fruit':'fruit','Name a cheese':'cheese','Name a US state capital':'statecap','Name a constellation':'constellation','Name a tree':'tree','Name a gemstone':'gem','Name a style of dance':'dance','Name a herb or spice':'spice','Name a shark':'shark','Name a kind of bread':'bread','Name a European capital city':'eurocap','Name a fabric':'fabric','Name a card game':'cardgame','Name a bird':'bird'}
CLEVER={'nocoast':'liechtenstein,bhutan','element2':'einsteinium,mercury','dino':'pterodactyl,therizinosaurus','pasta':'orzo,gnocchi','bone':'stapes,coccyx','shakes':'titus andronicus,coriolanus','africa':'djibouti,eswatini','currency':'zloty,ngultrum','seax':'dead,sargasso','code':'brainfuck,html','moonx':'io,europa','olympic':'curling,biathlon','watermammal':'platypus,narwhal','fruit':'dragon fruit,tomato','cheese':'gouda,halloumi','statecap':'juneau,pierre','constellation':'orion,ophiuchus','tree':'baobab,sequoia','gem':'obsidian,moissanite','dance':'krump,tango','spice':'saffron,sumac','shark':'goblin,cookiecutter','bread':'sourdough,pumpernickel','eurocap':'reykjavik,ljubljana','fabric':'seersucker,denim','cardgame':'egyptian rat screw,exploding kittens','bird':'shoebill,cassowary'}
GEM={'nocoast':'eswatini','element2':'praseodymium','dino':'nqwebasaurus','pasta':'su filindeu','bone':'vomer','shakes':'the two noble kinsmen','africa':'sao tome and principe','currency':'ngwee','seax':'bellingshausen','code':'intercal','moonx':'sycorax','olympic':'nordic combined','watermammal':'vaquita','fruit':'mangosteen','cheese':'casu marzu','statecap':'pierre','constellation':'camelopardalis','tree':'bristlecone pine','gem':'painite','dance':'schuhplattler','spice':'grains of paradise','shark':'cookiecutter','bread':'injera','eurocap':'vaduz','fabric':'baize','cardgame':'snip snap snorem','bird':'lammergeier','capital':'ngerulmud','country':'tuvalu','city':'ouagadougou'}
FAMOUS={'capital':'canberra,ottawa'}
KEEP={'city','country','capital','river','island','language','constellation','element2','boardgame','pokemon','code','color'}
JUNK=set('jack runner kiss split separate wrap laundry flatwork bottom shell launch gang drove bit cutter engage computer trial rope stuff web train patch flash gore end rag save all rep layer pen poll button lead rain maria cup hand derby product civil butter host date leg arm short round long extension phrase break ban mark ore sent anna spread bird insect fish drove gat hag product throwing stinger bareboat hand luggage young rough game runt stock wheel silver bottle must spider grid'.split())
TIER=[10,15,30,60,85,100]
def names(s):return[clean(x)for x in s.split('=')if clean(x)]
sets={}
UNION={'videogame':'+videogame','boardgame':'+boardgame','city':'+city'}
for l in[x for f in('lists','lists2','lists3')for x in open(f'{HERE}/{f}.txt')]:
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    r=l.split('|');r+=['']*(11-len(r));assert r[0]not in sets,r[0];UNION.update({r[0]:r[10]}if r[10]else{});sid,th,q,drop=r[:4];ent=[]
    for t,f in zip(TIER,r[4:10]):
        for x in f.split(','):
            if x.strip():ent.append([t,names(x)])
    sets[sid]={'t':th,'q':q,'x':[x for x in drop.split(',')if x],'e':ent}
old=json.loads(subprocess.check_output(['node','-e','const d=require(process.argv[1]);console.log(JSON.stringify(d.BANK.map(b=>[b.q,b.a])))',HERE+'/../../public/deep-data.js']))
for q,a in old:
    s=sets[OLD.get(q)]if q in OLD else None
    if q=='Name a type of pasta':s=sets['pasta']
    if s is None:print('no set for',q);continue
    had=bool(s['e']);n=len(a);sid=OLD[q]
    for i,x in enumerate(a):
        t=(10 if i<7 else 30 if i<min(24,n*.4)else 60 if i<n*.66 else 85)if not had or sid=='element2'else 60 if i<n*.5 else 85
        s['e'].append([t,names(x.replace('/','='))])
for sid,v in list(CLEVER.items())+list(GEM.items()):
    for w in v.split(','):
        w=clean(w);t=15 if CLEVER.get(sid)==v else 100
        hit=[e for e in sets[sid]['e']if w in e[1]]
        if t==100:
            for e in sets[sid]['e']:
                if e[0]==100:e[0]=85
        if hit:hit[0][0]=t;hit[0][1].remove(w);hit[0][1].insert(0,w)
        else:sets[sid]['e'].append([t,[w]])
sets['element2']['q']='Name a chemical element'
# merge: first mention wins; extra sources add names nobody ranked
out={}
for sid,s in sets.items():
    seen={};rows=[]
    drop=s['x']
    def bare(n):
        w=n.split()
        for d in drop:
            dw=d.split()
            if len(w)>len(dw)and w[-len(dw):]==dw:w=w[:-len(dw)]
            if len(w)>len(dw)and w[:len(dw)]==dw:w=w[len(dw):]
        return' '.join(w)
    def add(t,ns,raw=False):
        given=ns
        ns=[n for n in dict.fromkeys(m for n in ns for m in([n]+[bare(n)]*(Z(bare(n),'en')<3.6)if raw and bare(n)!=n else[bare(n)]))if n and ok(n)]
        if not ns:return
        look=ns+([bare(n)for n in given if bare(n)]if raw else[])
        hit=next((seen[k]for n in look for k in(key(n),key(n).rstrip('s'),key(n)+'s')if k in seen),None)
        if hit is None:hit=[t,[]];rows.append(hit)
        elif raw is False and t==100:hit[0]=100
        for n in ns:
            if key(n)not in seen:seen[key(n)]=hit;hit[1].append(n)
    for t,ns in sorted(s['e'],key=lambda e:{100:0,15:1}.get(e[0],2)):add(t,ns)
    cur=len(rows)
    if sid in EXTRA:
        for x in EXTRA[sid]():
            ns=[clean(y)for y in re.sub(r'\(.*?\)','',x).split('=')if ok(y)]
            if not ns:continue
            if sid not in KEEP:ns=[n for n in ns if' 'in n or Z(n,'en')<4.7]
            ns=[n for n in ns if n not in JUNK and not re.search(r'monetary unit|^the |^of |hand me down|whatsis|old school|^genus | person$|^misc',n)]
            if ns:add(60 if max(min(Z(w,'en')for w in n.split())for n in ns)>=(4.1 if sid!='city'else 4.3)else 85,ns,True)
    out[sid]=(s,rows,cur)
# ---- word list for the letter prompts
wl=set();VERB=set();NOUN=set();ADJ=set()
for f in('noun','verb','adj','adv'):
    for l in open(glob.glob(DB+f'/x-wordnet*/package/dict/index.{f}')[0]):
        w=l.split(' ')[0]
        if l[0]!=' 'and re.fullmatch('[a-z]{2,16}',w):wl.add(w);{'noun':NOUN,'verb':VERB,'adj':ADJ,'adv':ADJ}[f].add(w)
exc=set('men women children feet teeth mice geese oxen people was were been had has did done gone went came ran sang sung swam swum drank drunk began begun wrote written spoke spoken broke broken chose chosen drove driven rode ridden rose risen froze frozen stole stolen wove woven wore worn tore torn bore born swore sworn threw thrown grew grown knew known flew flown blew blown drew drawn saw seen ate eaten fell fallen gave given took taken shook shaken forgot forgotten hid hidden bit bitten got gotten sat stood understood told sold held kept slept wept crept swept felt dealt meant built sent spent lent bent lost left caught taught bought brought thought fought sought found bound ground wound hung rang rung sprang sprung stuck struck stung swung spun won shone shot slid fed led bled bred fled met read said paid laid lay lain made heard dug clung flung slung wrung strode woke woken awoke knives wives lives wolves leaves loaves shelves halves calves thieves elves selves scarves hooves oneself himself herself itself themselves myself yourself ourselves this that these those they them their theirs she her hers his him our ours your yours you who whom whose which what where when why how and but for nor yet with from into onto upon within without against among between beneath through during until since because although though unless whereas whether while anybody anyone anything somebody someone something everybody everyone everything nobody nothing could would should might must shall cannot indices vertices matrices appendices crises analyses oases theses fungi cacti alumni nuclei stimuli criteria phenomena bacteria strata larvae antennae vertebrae'.split())
proper=set()
for o,(w,_,_)in S.items():
    for x in w:
        if x[:1].isupper():proper.add(x.lower())
lowerw={x for w,_,_ in S.values()for x in w if x.islower()}
NV=NOUN|VERB
def base(w):
    if w in wl:return True
    if w in exc:return True
    for a,b,P in(('s','',NV),('es','',NV),('ies','y',NV),('ed','',VERB),('ed','e',VERB),('ied','y',VERB),('ing','',VERB),('ing','e',VERB),('er','',ADJ),('er','e',ADJ),('est','',ADJ),('est','e',ADJ),('ier','y',ADJ),('iest','y',ADJ)):
        b2=w[:-len(a)]+b
        if w.endswith(a)and b2 in P and len(b2)>=3 and not(a=='s'and b2[-1]=='s')and Z(b2,'en')>2 and not(b2 in proper and b2 not in lowerw):return True
    m=re.fullmatch(r'(.*?)([bdglmnprt])\2(ed|ing)',w);return bool(m and m[1]+m[2]in VERB)
words=[]
for w in top_n_list('en',250000):
    if re.fullmatch('[a-z]{2,16}',w)and base(w)and ok(w)and not(w in proper and w not in lowerw)and(len(w)>3 or Z(w,'en')>3.6):words.append(w)
inw=set(words);rest=[w for w in sorted(wl)if w not in inw and len(w)>3 and ok(w)and not(w in proper and w not in lowerw)]
lemma=[w for w in words if w in wl]
print('words',len(words),'+',len(rest))

# ---- the big lists and the word lists, best known first. Points come from the place on the list, in server/deep.js.
import big,more
ALLW=words+rest
BIG=big.sets(ok,clean,Z,S,I,hypo,find,RAWI,ALLW)
LOOSE={k:BIG.pop(k)for k in list(BIG)if k[0]=='+'}
LOOSE['+hero']=[[clean(x)]for x in json.load(open(DB+'/n-superheroes/package/superheroes.json'))];UNION['superhero']='+hero'
BIG.update(more.sets(ok,clean,Z,S,I,hypo,find,RAWI,ALLW,{'adj':ADJ,'verb':VERB},{w for w in proper if w not in lowerw}))
for a in[a for a in BIG if a in out]:print('   id taken, now',a+'2');BIG[a+'2']=BIG.pop(a)
# lists that also take every answer from another list
def rowsof(i):return LOOSE[i]if i in LOOSE else[r[1]for r in out[i][1]]if i in out else BIG[i]['rows']
for sid,us in UNION.items():
    s,rows,cur=out[sid];seen={key(n)for r in rows for n in r[1]}
    for u in us.split(','):
        u=u.strip()
        if not u:continue
        try:R=list(rowsof(u))
        except KeyError:print('   no list called',u,'for',sid);continue
        for ns in R:
            if any(key(n)in seen or key(n)+'s'in seen or key(n).rstrip('s')in seen for n in ns):continue
            ns=[n for n in ns if ok(n,True)]
            if ns:rows.append([85,ns]);seen|={key(n)for n in ns}
J={'sets':{},'words':' '.join(words),'rare':' '.join(rest)}
tot=0
for sid,(s,rows,cur)in out.items():
    c={t:sum(r[0]==t for r in rows)for t in TIER};tot+=len(rows)
    print(f"{sid:14}{len(rows):6} hand {cur:4}",c)
    # h: how many of the 85 point answers were ranked by hand (they come first)
    J['sets'][sid]={'t':s['t'],'q':s['q'],'x':s['x'],'n':len(rows),'h':sum(r[0]==85 for r in rows[:cur]),'a':{str(t):'|'.join('='.join(r[1])for r in rows if r[0]==t)for t in TIER}}
for sid,b in BIG.items():
    tot+=len(b['rows']);d=[clean(x)for x in b['clever'].split(',')if x];c=[i for i,r in enumerate(b['rows'])if r[0]in d or any(x in r for x in d)]
    print(f"{sid:18}{len(b['rows']):6}",', '.join(r[0]for r in b['rows'][:4]),'...',', '.join(r[0]for r in b['rows'][40:43]),'...',', '.join(r[0]for r in b['rows'][-2:]))
    J['sets'][sid]={'t':b['t'],'q':b['q'],'x':b['x'],'n':len(b['rows']),**({'f':1}if b['letter']else{}),**({'z':1}if b.get('exact')else{}),**({'c':c}if c else{}),'l':'|'.join('='.join(r)for r in b['rows'])}
print('lists',len(J['sets']),'answers',tot);json.dump(J,open(HERE+'/../../server/deep-db.json','w'),separators=(',',':'),ensure_ascii=True)

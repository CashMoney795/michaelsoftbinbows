# Word prompts that need a list (rhymes, other words for, fill in the blank, adjectives and verbs), and about 150 categories read from WordNet.
import re,os,glob,collections
DB=os.environ.get('DEEPDB','/tmp/db')
RHYME='light day blue cat dog car star moon tree sea rain snow night play gold book cook king ring song bell ball wall tall fish dish cake lake game name fame time rhyme wine pine bed red head bread bear chair hair hat rat bat nose rose toes show slow go shoe two zoo fun sun run duck truck luck rock sock clock hop top stop pig big wig pink drink sink jump bump pump town crown clown house mouse key bee free fly sky pie boat goat coat door floor four fire tired wire train brain plane beach peach teach power flower shower station nation ocean money honey funny bunny kitty city pretty dance chance france'.split()
SYN={'big':'big','small':'small','happy':'happy','sad':'sad','angry':'angry','fast':'fast','smart':'smart','stupid':'silly','pretty':'pretty','ugly':'ugly','good':'good','bad':'bad','funny':'funny','scared':'afraid','tired':'tired','strong':'strong','weak':'weak','old':'old','new':'new','cold':'cold','hot':'hot','rich':'rich','poor':'poor','quiet':'quiet','loud':'loud','strange':'strange','easy':'easy','hard':'difficult','brave':'brave','mean':'cruel','nice':'nice','crazy':'crazy','lazy':'lazy','dirty':'dirty','clean':'clean','great':'wonderful','boring':'boring','beautiful':'beautiful','important':'important','dark':'dark','bright':'bright','fat':'fat','thin':'thin','walk':'walk','run':'run','talk':'talk','say':'say','look':'look','eat':'eat','laugh':'laugh','cry':'cry','hit':'hit','throw':'throw','steal':'steal','break':'break','fight':'fight','make':'make','jump':'jump','sleep':'sleep','think':'think','move':'move','cut':'cut','hide':'hide','help':'help','want':'want','hate':'hate','love':'love','money':'money','friend':'friend','house':'house','job':'job','idea':'idea','problem':'problem','party':'party','trash':'rubbish','fool':'fool','boss':'boss','group':'group','mistake':'mistake','path':'path','noise':'noise','nonsense':'nonsense','child':'child','piece':'piece','end':'end','start':'begin','surprised':'surprised','confused':'confused','proud':'proud','jealous':'jealous','shy':'shy','calm':'calm','excited':'excited','amazing':'amazing','terrible':'terrible','empty':'empty','secret':'secret','rude':'rude','honest':'honest','stubborn':'stubborn','greedy':'greedy','perfect':'perfect','huge':'huge'}
BLANK='ball house light book man fire water line board back hand head foot eye sun moon star rain snow ice sand sea land air wind storm earth stone rock wood paper glass iron gold silver red black white blue green brown grey cat dog horse bird fish pig cow chicken bear butter cheese cake bread milk egg apple berry nut bean pot pan box bag cup bottle table chair bed room door window wall floor roof yard garden field park road street way walk run jump play game card time day night week year news mail post phone key lock ring bell band horn drum stick bar tree flower leaf grass weed root seed corn pepper tea coffee bone blood heart skin hair tooth nose ear neck arm finger nail toe knee skirt shirt shoe coat hat cap belt tie glove bike car truck bus train boat ship plane port station shop store market cart mill saw hammer pin needle thread net rope chain wire pipe tube tank gun shot bomb knife sword king queen master lord lady girl boy baby mother father child friend mate maker keeper worker driver player fighter hunter work school class test note pad pen brush paint picture show film stage song dance life death love sick hot cold high low big little old new dry wet soft hard sweet sour over under up down out off half double super self'.split()
WN='''nature|Name a kind of whale or dolphin|cetacean|
nature|Name a monkey or ape|primate|any placental
nature|Name a rodent|rodent|
nature|Name a big or small cat, wild or not|feline|
nature|Name a snake|snake|limbless
nature|Name a lizard|lizard|relatively
nature|Name a turtle or tortoise|turtle|any of various aquatic
nature|Name a frog or toad|frog|any of various tailless
nature|Name a butterfly or moth|lepidopterous insect|
nature|Name a beetle|beetle|insect having
nature|Name a bee, wasp or ant|hymenopterous insect|
nature|Name a spider, scorpion or tick|arachnid|
nature|Name a crustacean|crustacean|
nature|Name a shellfish, snail or squid|mollusk|
nature|Name a bird of prey|bird of prey|
nature|Name a duck, goose or swan|anseriform bird|
nature|Name a parrot|parrot|usually brightly
nature|Name a seabird|seabird|
nature|Name a wading bird|wading bird|
nature|Name a songbird|oscine|
nature|Name an owl|owl|nocturnal bird
nature|Name a hoofed animal|ungulate|
nature|Name an antelope, cow, sheep or goat|bovid|
nature|Name a deer|deer|distinguished
nature|Name a marsupial|marsupial|
nature|Name a dog, wolf or fox|canine|any of various fissiped
nature|Name a weasel, otter, badger or skunk|musteline mammal|
nature|Name a bat|bat|nocturnal mouselike
nature|Name a mushroom or fungus|fungus|an organism
nature|Name a fern|fern|any of numerous
nature|Name a grass or grain|grass|narrow-leaved
nature|Name an evergreen or cone tree|conifer|
nature|Name a nut tree or a nut|nut|usually large hard
nature|Name a bush or shrub|shrub|a low woody
nature|Name a climbing plant|vine|
nature|Name a garden plant|herb|a plant lacking
nature|Name a cactus or desert plant|succulent|
nature|Name a weed|weed|any plant that crowds
nature|Name a wildflower|wildflower|
nature|Name an orchid|orchid|any of numerous
nature|Name a palm tree|palm|any plant of the family
nature|Name an oak, maple or other leafy tree|angiospermous tree|
nature|Name a mineral|mineral|solid homogeneous
nature|Name a kind of rock|rock|material consisting
nature|Name a metal or alloy|metal|any of several chemical
nature|Name an acid|acid|any of various water
nature|Name a gas|gas|a fluid in the gaseous
nature|Name a muscle|muscle|contractile
nature|Name an organ of the body|organ|fully differentiated
nature|Name a part of a plant|plant part|
nature|Name a disease|disease|an impairment
nature|Name a fear, by its proper name|phobia|
nature|Name a branch of science|science|a particular branch
nature|Name a unit of measurement|unit of measurement|
nature|Name a cloud, wind or storm|atmospheric phenomenon|
nature|Name a landform|geological formation|
nature|Name a body of water|body of water|
nature|Name a kind of soil, clay or earth|soil|the part of the earth
nature|Name a star or constellation|INST star|a celestial body
food|Name a berry|berry|any of numerous small
food|Name a meat|meat|the flesh of animals
food|Name a cut of beef, pork or lamb|cut of meat|
food|Name a sausage or hot dog|sausage|highly seasoned
food|Name a seafood dish or edible fish|seafood|
food|Name a main dish|dish|a particular item
food|Name a soup, stew or chowder|stew|food prepared
food|Name something baked|baked goods|
food|Name a cake|cake|baked goods
food|Name a cookie or biscuit|cookie|any of various small
food|Name a pie, tart or pastry|pastry|any of various baked
food|Name a cocktail snack or starter|appetizer|
food|Name a citrus fruit|citrus|any of numerous
food|Name a salad|salad|food mixtures
food|Name a bean, pea or lentil|legume|the fruit or seed
food|Name a fat, oil or spread|edible fat|
food|Name a sweet|sweet|a food rich
food|Name a flour, grain or cereal|foodstuff|
food|Name something made from milk|dairy product|
things|Name a boat or ship|vessel|a craft designed
things|Name a sailing ship|sailing vessel|
things|Name a warship|warship|
things|Name an aircraft|aircraft|
things|Name a kind of car|car|a motor vehicle
things|Name a truck|truck|an automotive
things|Name a carriage, cart or wagon|horse-drawn vehicle|
things|Name a part of a car|INPART car|
things|Name a building|building|a structure that has
things|Name a house or home|house|a dwelling
things|Name a room|room|an area within
things|Name a shop or store|mercantile establishment|
things|Name a place to eat or drink|restaurant|
things|Name a bag, case or purse|bag|a flexible container
things|Name a bottle, jar or jug|vessel|an object used
things|Name a container|container|any object that can be used
things|Name a cup, glass or mug|drinking vessel|
things|Name a plate, bowl or other dish|crockery|
things|Name a knife, fork or other cutlery|cutlery|
things|Name a kitchen gadget|kitchen utensil|
things|Name a lamp or light|source of illumination|
things|Name a machine|machine|any mechanical or electrical
things|Name a saw, drill or power tool|power tool|
things|Name something that cuts|cutting implement|
things|Name something you hit things with|hammer|a hand tool
things|Name a gun or firearm from history|firearm|
things|Name a sword, knife or dagger|weapon|any instrument
things|Name a piece of armor|armor|protective covering made of metal
things|Name a lock, latch or fastener|fastener|
things|Name a screw, nail, pin or bolt|pin|a small slender
things|Name a rope, knot or cord|rope|a strong line
things|Name a knot or hitch|knot|any of various fastenings
things|Name a chair or seat|seat|furniture that is designed for sitting
things|Name a table or desk|table|a piece of furniture having
things|Name a bed|bed|a piece of furniture that provides
things|Name a curtain, rug or cover|cloth covering|
things|Name a coat or jacket|coat|an outer garment
things|Name a dress, skirt or gown|woman's clothing|
things|Name a pair of pants or shorts|trouser|
things|Name something you wear under your clothes|undergarment|
things|Name a uniform or costume|attire|
things|Name a piece of jewelry|jewelry|
things|Name a hairstyle or beard|hairdo|
things|Name a cosmetic or toiletry|toiletry|
things|Name a kind of paper|paper|a material made of cellulose
things|Name a book, by type|book|a written work
things|Name a document or form|document|writing that provides
things|Name a clock, watch or timer|timepiece|
things|Name a measuring instrument|measuring instrument|
things|Name a scientific instrument|scientific instrument|
things|Name a medical instrument|medical instrument|
things|Name a camera, screen or other electronic gadget|electronic equipment|
things|Name a computer, or a part of one|computer|a machine for performing
things|Name a toy|plaything|
things|Name a piece of sports equipment|sports equipment|
things|Name a game|game|a contest with rules
things|Name a coin or piece of money|coin|a flat metal
things|Name a fuel or explosive|explosive|a chemical substance
things|Name a dye, paint or pigment|coloring material|
things|Name a wood or timber|wood|the hard fibrous
things|Name a glue, wax or resin|adhesive material|
things|Name a stone or brick for building|building material|
culture|Name a kind of song|song|a short musical
culture|Name a stringed instrument|stringed instrument|
culture|Name a wind instrument|wind instrument|
culture|Name a drum, bell or other percussion instrument|percussion instrument|
culture|Name a religion, or a branch of one|religion|an institution
culture|Name a god or goddess from any mythology|deity|
culture|Name a feeling or emotion|emotion|
culture|Name a shape|shape|the spatial arrangement
culture|Name a holiday or feast day|calendar day|
culture|Name a style of building or art|artistic style|
culture|Name a kind of poem|poem|
culture|Name a punctuation mark or symbol|mark|a written or printed
culture|Name a letter of any alphabet|letter|the conventional characters
culture|Name a swimming stroke, dive or kick|athletic game|
culture|Name a kind of party or gathering|party|an occasion
culture|Name a ceremony|ceremony|
culture|Name a crime|crime|
people|Name somebody in your family tree|relative|a person related
people|Name a kind of artist|artist|a person whose creative
people|Name somebody who works in science|scientist|a person with advanced
people|Name a doctor, nurse or health worker|health professional|
people|Name a soldier or sailor, by rank or type|serviceman|
people|Name somebody who works with their hands|skilled worker|
people|Name somebody who plays a sport, by position|athlete|
people|Name a musician, by instrument or role|musician|artist who composes
people|Name a leader or boss, by title|leader|a person who rules
people|Name a religious person, by title|religious person|
people|Name an insult that is not a swear word|unpleasant person|
people|Name a person from a place, like Canadian|inhabitant|
people|Name a fan or expert, by proper name|enthusiast|
places|Name a lake|INST lake|
places|Name a desert|INST desert|
places|Name a waterfall|INST waterfall|
places|Name a gulf, bay or strait|INSTS gulf,bay,strait,channel,sound|
places|Name a battle|INST battle|
places|Name a war|INST war|
places|Name a capital city, old or new|INST national capital|'''
KEEP1={'red':{'infrared'},'king':{'viking'},'ring':{'earring','bullring'},'bed':{'seedbed','flatbed','roadbed','riverbed','sickbed','daybed','airbed','hotbed','testbed','sunbed'},'table':{'timetable','turntable','worktable','roundtable'},'ship':{x+'ship'for x in'battle space star flag air steam war friend owner member leader champion scholar relation hard town partner citizen court fellow inter kin war wor trans'.split()},'station':{'workstation','playstation','substation'},'car':{'sidecar','streetcar','racecar','railcar','handcar','boxcar'}}
def sets(ok,clean,Z,S,I,hypo,find,inst,WORDS,POS,proper):
    out={};known=set(WORDS);rank={w:i for i,w in enumerate(WORDS)}
    def put(sid,theme,q,rows,least=24,**k):
        seen=set();r=[]
        for ns in rows:
            ns=[n for n in dict.fromkeys(clean(n)for n in ns)if n and ok(n)and n.replace(' ','')not in seen]
            if ns:seen|={n.replace(' ','')for n in ns};r.append(ns)
        if len(r)<least:return
        out[sid]=dict(t=theme,q=q,x=k.get('x',[]),rows=r,letter=k.get('letter',False),clever=k.get('clever',''),pearl='',exact=k.get('exact',False))
    here=os.path.dirname(os.path.abspath(__file__));TP=dict(l.rstrip('\n').split('|')for l in open(here+'/tops.txt')if'|'in l)
    # rhymes, by sound
    pr=collections.defaultdict(list)
    for l in open(glob.glob(DB+'/g/cmu/cmudict.dict')[0],encoding='latin1'):
        p=l.split('#')[0].split();w=re.sub(r'\(\d\)','',p[0]);ph=p[1:];i=max((j for j,x in enumerate(ph)if x[-1]in'12'),default=0);pr[w].append(tuple(re.sub(r'\d','',x)for x in ph[i:]))
    tail=collections.defaultdict(set)
    for w in known:
        for t in pr.get(w,()):tail[t].add(w)
    had=set()
    for w in RHYME:
        if not pr.get(w)or pr[w][0]in had:continue
        had.add(pr[w][0])
        c={x for t in pr.get(w,())[:1]for x in tail[t]}-{w}
        put('rh-'+w,'words',f'Name a word that rhymes with {w.upper()}',[[x]for x in sorted(c,key=rank.get)],exact=True,least=20)
    moby={}
    for l in open(DB+'/g/moby/words.txt',encoding='utf8'):
        p=l.strip().split(',');moby[p[0]]=p[1:]
    ms={k:set(v)for k,v in moby.items()}
    for w,h in SYN.items():
        H=ms.get(h,set())|{h};c=[]
        for x in dict.fromkeys(moby.get(h,[])+(moby.get(w,[])if w!=h else[])):
            X=ms.get(x)
            if clean(x)==w or len(clean(x))<3 or not X:continue
            near=len(X&H)/(len(X)*len(H))**.5
            if h in X and near>.16 or near>.3:c.append((near*9+min(Z(x,'en'),4.6)*.55-(.9 if' 'in x else 0),x))
        c=[x for _,x in sorted(c,reverse=True)];c=[x for x in TP.pop('sy-'+w,'').split(',')if x]+([h]if h!=w else[])+c
        put('sy-'+w,'words',f'Name another word or phrase for {w.upper()}',[[x]for x in c],least=30)
    # fill in the blank
    pre=collections.defaultdict(dict);post=collections.defaultdict(dict);bl=set(BLANK)
    names=set(I)|known
    for n in names:
        n=n.lower().replace('_',' ');w=n.split(' ')
        if len(w)==2 and all(re.fullmatch('[a-z]{2,}',x)for x in w):
            if w[1]in bl:pre[w[1]].setdefault(w[0],n)
            if w[0]in bl:post[w[0]].setdefault(w[1],n)
        elif len(w)==1 and n.isalpha():
            for b in bl:
                if len(n)-len(b)>=2:
                    if n.endswith(b)and(b not in KEEP1 or n in KEEP1[b])and n[:-len(b)]in known and Z(n[:-len(b)],'en')>2.6:pre[b].setdefault(n[:-len(b)],n)
                    if n.startswith(b)and n[len(b):]in known and Z(n[len(b):],'en')>2.6:post[b].setdefault(n[len(b):],n)
    suf={'s','es','ed','er','ing','ly','al','en','ion','able','ish','ry','ty','in','on','an','it','is','at','ie','or','ar','est','age','ate','ive','ous','ment','ness','less','ful','y'}
    for D,way,q in((pre,'pre','Fill in the blank: ___ {}'),(post,'post','Fill in the blank: {} ___')):
        for b in BLANK:
            d={k:v for k,v in D[b].items()if k not in suf and k not in proper}
            r=sorted(d,key=lambda k:-(Z(d[k],'en')-(2.1 if' 'in d[k]else 0)+(.25*Z(k,'en'))))
            put(f'{way}-{b}','words',q.format(b.upper()),[[d[k],k]for k in r],least=36)
    for p,q in(('adj','adjective'),('verb','verb')):
        L=[w for w in WORDS if w in POS[p]and len(w)>2]
        for c in'abcdefghijlmnopqrstuvw':put(f'{p}-{c}','words',f'Name {"an"if p=="adj"else"a"} {q} that starts with {c.upper()}',[[w]for w in L if w[0]==c],exact=True,least=50)
    # categories straight from WordNet, with the best known answers from tops.txt in front
    INS={c for v in inst.values()for c in v}
    for i,l in enumerate(WN.splitlines()):
        t,q,w,p=l.split('|')
        try:
            if w.startswith('INST'):
                rows=[]
                for x in w.split(' ',1)[1].split(','):
                    o=find(x,p)[0]
                    for s in[o]+list(hypo(o)):
                        for c in inst.get(s,[]):rows.append(S[c][0])
            elif w.startswith('INPART'):continue
            else:o=find(w,p)[0];rows=[v for k,v in hypo(o).items()if k!=o and(k not in INS or w in('deity','calendar day','body of water','religion'))]
        except Exception as e:print('   no',q,w);continue
        sc=lambda ns:max((Z(clean(n),'en')-(1.6 if Z(clean(n),'en')>4.7 else 0)-(.5 if' 'in clean(n)else 0))for n in ns)
        rows=[[n for n in ns if not(Z(clean(n),'en')>5.2)and not(n[:1].isupper()and t=='people')or w=='inhabitant']for ns in rows];rows=[r for r in rows if r]
        sid='wn-'+re.sub('[^a-z]','',w.replace('INST','').lower())[:14]
        if w.startswith('INSTS'):sid='wn-bays'
        if sid in out:sid='wn-'+q.split()[-1].lower()
        assert sid not in out,sid
        tp=[clean(x)for x in TP.pop(sid,'').split(',')if x]
        if not tp:print('   no tops for',sid)
        by={}
        for ns in rows:
            for n in ns:by.setdefault(clean(n),ns)
        used=set();head=[]
        for x in tp:
            ns=by.get(x,[x]);head.append([x,*[n for n in ns if clean(n)!=x]]if id(ns)not in used else[x]);used.add(id(ns))
        put(sid,t,q,head+sorted([r for r in rows if id(r)not in used],key=lambda ns:-sc(ns)),least=30,letter=len(rows)>260)
    if TP:print('   tops not used',list(TP))
    return out

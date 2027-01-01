# The big lists: thousands of answers from open data, put in order of how well known each one is.
# build.py calls sets(ok,clean,Z) and turns the order into points. See SOURCES.md for where everything comes from.
import csv,json,glob,re,os,math,collections
csv.field_size_limit(10**8)
DB=os.environ.get('DEEPDB','/tmp/db');G=DB+'/g/'
def rd(p,**k):
    f=glob.glob(G+p)
    return csv.DictReader(open(f[0],encoding='utf8',errors='replace'),**k)if f else[]
T=lambda d,n:rd(f'tt/data/*/{d}/{n}')
num=lambda x,d=0:float(x)if x not in('','NA',None)and re.fullmatch(r'-?[\d.]+(e[+-]?\d+)?',str(x))else d
def sets(ok,clean,Z,S,I,hypo,find,inst,WORDS):
    out={}
    HERE=os.path.dirname(os.path.abspath(__file__));KNOWN={l.split('|')[0]:l.rstrip('\n').split('|')[1:]for l in open(HERE+'/known.txt',encoding='utf8')};FAME=[n for l in KNOWN.values()for n in l]
    NICK={clean(k):v.split(',')for k,v in{'Victor Wembanyama':'wemby','Shaquille O\'Neal':'shaq','Stephen Curry':'steph curry,steph','Kobe Bryant':'kobe','Kevin Durant':'kd','Giannis Antetokounmpo':'giannis','LeBron James':'lebron,bron,king james','Luka Doncic':'luka','Dwyane Wade':'d wade','Michael Jordan':'mj','Russell Westbrook':'russ','Magic Johnson':'magic','Anthony Edwards':'ant man','Dwayne Johnson':'the rock','Leonardo DiCaprio':'leo','Keanu Reeves':'keanu','Alex Rodriguez':'a rod','Rob Gronkowski':'gronk','Odell Beckham Jr.':'obj,odell','Saquon Barkley':'saquon','Lionel Messi':'messi','The Notorious B.I.G.':'biggie,biggie smalls','2Pac':'tupac,tupac shakur','Kanye West':'ye,kanye','Taylor Swift':'taylor,t swift,tswift','Justin Bieber':'bieber,jb','Ariana Grande':'ariana,ari','Billie Eilish':'billie','Snoop Dogg':'snoop,snoop dog','Tyler The Creator':'tyler','Kendrick Lamar':'kendrick,k dot','Nicki Minaj':'nicki','Rihanna':'riri','Eminem':'slim shady,marshall mathers','Travis Scott':'travis','Beyonce':'queen b,beyonce knowles','Selena Gomez':'selena','Sabrina Carpenter':'sabrina','Olivia Rodrigo':'olivia','Childish Gambino':'donald glover','XXXTentacion':'x','A$AP Rocky':'asap rocky','YoungBoy Never Broke Again':'nba youngboy,youngboy','The Beatles':'beatles','Star Wars':'star wars a new hope','Simone Biles':'simone','Serena Williams':'serena','Usain Bolt':'usain','Babe Ruth':'the babe,bambino','Shohei Ohtani':'shohei','Dr. Seuss':'theodor geisel','J.K. Rowling':'joanne rowling','R.L. Stine':'rl stine','Lewis Hamilton':'lewis','Max Verstappen':'max','Muhammad Ali':'cassius clay','SpongeBob SquarePants':'spongebob','Conor McGregor':'conor','Khabib Nurmagomedov':'khabib'}.items()}
    fine=lambda s:bool(clean(s))and len(clean(s))<=46 and len(clean(s).split())<=8 and ok(clean(s),True)and not re.search(r'[^\x00-\x7f]{3}',s)
    # r: names best known first, or {name:score}. top: names to put first, by hand. alias: other ways to say each one.
    def put(sid,theme,q,r,top='',x='',alias=None,letter=False,least=24,cap=40000,clever='',pearl=''):
        if isinstance(r,dict):r=[k for k,v in sorted(r.items(),key=lambda kv:-kv[1])]
        rows=[];seen={}
        for n in[*[t for t in top.split(',')if t],*KNOWN.get(sid,[]),*r]:
            if not fine(n):continue
            ns=[clean(n)]+[clean(a)for a in[*(alias(n)if alias else[]),*NICK.get(clean(n),[])]if a and fine(a)]
            k=ns[0].replace(' ','')
            if k in seen or len(k)<2:continue
            row=[]
            for m in ns:
                j=m.replace(' ','')
                if j and j not in seen:seen[j]=1;row.append(m)
            if row:rows.append(row)
            if len(rows)>=cap:break
        if len(rows)<least:print('   small, skipped:',sid,len(rows));return
        out[sid]=dict(t=theme,q=q,x=[a for a in x.split(',')if a],rows=rows,letter=letter,clever=clever,pearl=pearl)
    def title(n):
        c=clean(n);a=[]
        m=re.match(r'(the|a|an) (.+)',c)
        if m:a.append(m[2])
        for s in(':',' - '):
            if s in n:a+=[y.strip()for y in n.split(s)if len(clean(y))>4]
        b=re.sub(r'\(.*?\)|\[.*?\]','',n).strip()
        if b!=n and b:a.append(b)
        if '&'in n:a.append(n.replace('&','and'))
        return a
    def surname():
        used=set()
        def f(n):
            w=[y for y in clean(n).split()if y not in('jr','sr','ii','iii','iv')]
            a=[' '.join(w)]
            if len(w)>1:
                l=' '.join(w[1:])if w[1]in('van','von','de','da','di','del','la','le','st','ten','dos','mac','al','el','bin','ibn')else w[-1]
                if l not in used and len(l)>3:used.add(l);a.append(l)
            return a
        return f
    # ---- films
    F=collections.Counter();year={};best={};ver={};genre=collections.defaultdict(set);cast=collections.Counter()
    for r in T('2026-11-24','productions.csv'):
        if r['kind']=='film':
            k=clean(r['title']);v=num(r['sitelinks']);F[r['title']]=max(F[r['title']],v)
            if v>best.get(k,0):best[k]=v;year[k]=int(num(r['year']))
    wiki=json.load(open(G+'movies/movies.json'));sc={}
    for m in wiki:
        if m['year']>=1930:
            b=F.get(m['title'],0);sc[m['title']]=b;y=m['year']
            for i,a in enumerate(m.get('cast')or[]):cast[a]+=(4+b)/(1+i*.35)*(1.6 if y>=1995 else 1 if y>=1970 else .5)
    top_c=max(cast.values())
    for m in wiki:
        if m['year']<1930:continue
        t=m['title'];k=clean(t);f=sum(math.log1p(cast[a])for a in(m.get('cast')or[])[:4])
        F[t]=max(F[t],0)+min(30,f*.9)*(1 if m['year']>=1975 else .4)+min(6,len(m.get('extract')or'')/250);
        if k in best and abs(m['year']-year[k])<2:ver[k]=(9e9,0)
        elif k in best or ver.get(k,(0,))[0]>=len(m.get('extract')or'')+1:continue
        else:year[k]=m['year'];ver[k]=(len(m.get('extract')or'')+1,0)
        genre[k]=set(m.get('genres')or[])
    for r in T('2025-07-29','movies.csv'):
        n=re.sub(r' // .*','',r['title']);
        if num(r['views'])>4e6:F[n]+=min(30,num(r['views'])/3e6)
    for r in T('2021-03-09','movies.csv'):F[r['title'].replace('&#39;',"'").replace('&amp;','&')]+=min(40,num(r['intgross'])/3e7)
    hit='Titanic,Frozen,Avatar,Avengers: Endgame,The Lion King,Toy Story,Barbie,Star Wars,Shrek,Jaws,Jurassic Park,Finding Nemo,Spider-Man,The Dark Knight,Black Panther,Cars,Home Alone,Elf,Moana,Mean Girls,Harry Potter and the Sorcerer\'s Stone,The Hunger Games,Twilight,Top Gun,Grease,Rocky,The Godfather,Forrest Gump,The Wizard of Oz,Inception,Interstellar,Oppenheimer,Wicked,Joker,Deadpool,Iron Man,Batman,Superman,The Matrix,Pulp Fiction,The Notebook,Back to the Future,Ghostbusters,E.T. the Extra-Terrestrial,The Incredibles,Up,Coco,Inside Out,Encanto,Despicable Me,Minions,Kung Fu Panda,How to Train Your Dragon,Madagascar,Ice Age,The Lego Movie,Sing,Trolls,Zootopia,Monsters, Inc.,Ratatouille,WALL-E'
    top=hit.replace('Monsters, Inc.','Monsters Inc').split(',')+KNOWN['movie']
    put('movie','screen','Name a movie',F,','.join(top[:57]),alias=title,letter=True,clever='parasite,everything everywhere all at once')
    fk=sorted(F,key=lambda k:-F[k]);ty=lambda f:[n for n in top if f(n)]+[n for n in fk if f(n)]
    for d in range(1940,2030,10):put(f'movie{d}','screen',f'Name a movie from the {d}s',[n for n in ty(lambda n:d<=year.get(clean(n),0)<d+10)],alias=title)
    for g,q in{'Horror':'a horror movie','Comedy':'a comedy movie','Animated':'an animated movie','Science Fiction':'a science fiction movie','Romance':'a romance movie','Superhero':'a superhero movie','Western':'a western movie','Musical':'a movie musical','Action':'an action movie','Fantasy':'a fantasy movie','Mystery':'a mystery movie','Thriller':'a thriller movie','Sports':'a sports movie','War':'a war movie','Family':'a family movie','Adventure':'an adventure movie','Crime':'a crime movie','Biography':'a movie about a real person','Spy':'a spy movie','Disaster':'a disaster movie','Slasher':'a slasher movie','Dance':'a dance movie','Teen':'a teen movie','Martial Arts':'a martial arts movie','Historical':'a historical movie','Supernatural':'a supernatural movie'}.items():put('movie-'+clean(g).replace(' ',''),'screen','Name '+q,ty(lambda n:g in genre.get(clean(n),())and not(g=='War'and'Comedy'in genre[clean(n)])),alias=title)
    COL='red orange yellow green blue purple violet pink black white brown gray grey gold golden silver scarlet crimson emerald ruby turquoise indigo'.split()
    NUM='one two three four five six seven eight nine ten eleven twelve thirteen twenty thirty forty fifty sixty hundred thousand million first second third'.split()
    ANI=set('dog dogs cat cats lion tiger bear bears wolf wolves bird birds fish shark snake snakes rabbit fox horse horses monkey monkeys apes ape eagle hawk swan duck bee bees spider rat rats mouse bull panda penguin dragon crow raven dove butterfly elephant whale dolphin turtle frog pig deer goat owl crocodile panther leopard jaguar ants wasp worm scorpion cobra python dinosaur falcon rooster chicken turkey squirrel beaver lamb sheep kangaroo'.split())
    BOD=set('heart hearts eye eyes hand hands face head arms arm legs leg foot feet hair lips mouth skin bones bone blood finger fingers shoulder back body neck teeth tongue knees hips brain nose ear ears cheek chin soul toes'.split())
    FAM=set('mother father mama papa mom dad brother brothers sister sisters son daughter wife husband baby cousin uncle aunt grandma grandpa family parents child children kid kids bride king queen prince princess'.split())
    TIME=set('day days night nights morning midnight evening monday tuesday wednesday thursday friday saturday sunday january february march april june july august september october november december summer winter spring autumn christmas halloween year years hour hours minute tomorrow yesterday today tonight weekend'.split())
    PLC=set('paris london york california texas hollywood chicago america american vegas detroit brooklyn manhattan miami boston philadelphia tokyo berlin rome moscow africa egypt china japan india mexico cuba spain alabama georgia kentucky tennessee nashville memphis carolina virginia city town street road river island mountain ocean hotel house home beach school church bridge castle'.split())
    WEA=set('rain sun snow wind storm thunder lightning sky moon star stars sunshine cloud clouds rainbow fire water sea ocean ice earth world sunny hurricane tornado'.split())
    FOOD=set('sugar honey candy apple cherry pie cake bread butter milk coffee tea wine chocolate peach banana lemon watermelon strawberry cinnamon pepper salt jelly jam orange juice pizza chicken cheese soup bacon egg eggs meatballs ratatouille popcorn cookie cookies gingerbread waffle potato onion spice burger fish chips'.split())
    KINDS=[('color','with a color in the title',lambda w:any(x in COL for x in w)),('number','with a number in the title',lambda w:any(x in NUM or x.isdigit()for x in w)),('animal','with an animal in the title',lambda w:bool(ANI&set(w))),('body','with a body part in the title',lambda w:bool(BOD&set(w))),('family','with a family member or a royal in the title',lambda w:bool(FAM&set(w))),('time','with a day, month, season or time of day in the title',lambda w:bool(TIME&set(w))),('place','with a place in the title',lambda w:bool(PLC&set(w))),('sky','with weather, water, fire or the sky in the title',lambda w:bool(WEA&set(w))),('food','with a food or drink in the title',lambda w:bool(FOOD&set(w))),('oneword','with a one word title',lambda w:len(w)==1),('long','with a title of five words or more',lambda w:len(w)>=5),('love','with LOVE in the title',lambda w:'love'in w or'lovers'in w or'loving'in w),('you','with YOU or YOUR in the title',lambda w:'you'in w or'your'in w),('man','with MAN, MEN, BOY or GIRL in the title',lambda w:bool({'man','men','boy','boys','girl','girls','woman','women','lady'}&set(w))),('dead','with something spooky in the title',lambda w:bool({'dead','death','ghost','monster','monsters','devil','blood','vampire','zombie','haunted','grave','witch','witches','evil','demon','hell','halloween','dark','nightmare','killer','creature','phantom','bones','scream','fear'}&set(w)))]
    def bykind(pre,theme,noun,lst):
        for k,q,f in KINDS:put(f'{pre}-{k}',theme,f'Name {noun} {q}',[n for n in lst if f(clean(re.sub(r'\(.*?\)','',n)).split())],alias=title,cap=6000)
    bykind('movie','screen','a movie',[n for n in top]+fk)
    # ---- actors
    put('actor','screen','Name a movie actor or actress',cast,'Tom Cruise,Leonardo DiCaprio,Will Smith,Brad Pitt,Tom Hanks,Zendaya,Dwayne Johnson,Jennifer Lawrence,Ryan Reynolds,Johnny Depp,Adam Sandler,Tom Holland,Robert Downey Jr.,Scarlett Johansson,Margot Robbie,Timothee Chalamet,Morgan Freeman,Chris Hemsworth,Ryan Gosling,Jim Carrey,Kevin Hart,Denzel Washington,Angelina Jolie,Sydney Sweeney,Emma Stone,Jack Black,Keanu Reeves,Samuel L. Jackson,Emma Watson,Jennifer Aniston',alias=surname(),letter=True,cap=12000,clever='steve buscemi,willem dafoe')
    # ---- television
    V=collections.Counter()
    for r in T('2025-07-29','shows.csv'):
        n=re.sub(r' // .*','',r['title']);n=re.sub(r'^Views from.*','',n);n=re.sub(r': (Season|Limited Series|Series|Part|Volume|Book|Chapter|The Complete|Collection|Temporada).*','',n);V[n]+=num(r['views'])/1e6
    for r in T('2026-11-24','productions.csv'):
        if r['kind']!='film'and num(r['sitelinks'])>1:V[r['title']]+=num(r['sitelinks'])*9
    for r in T('2019-01-08','IMDb_Economist_tv_ratings.csv'):V[r['title']]+=20+num(r['share'])*8
    for r in T('2021-09-21','nominees.csv'):
        if r['type']=='Nominee'or r['type']=='Winner':V[r['title']]+=1.5
    [V.pop(k,0)for k in('','title','Title','NA','na')];put('tvshow','screen','Name a TV show',V,'SpongeBob SquarePants,The Simpsons,Friends,Stranger Things,The Office,Family Guy,Breaking Bad,Game of Thrones,Grey\'s Anatomy,The Walking Dead,Squid Game,Wednesday,Seinfeld,Survivor,Jeopardy!,South Park,The Big Bang Theory,Modern Family,Outer Banks,The Flash,Supernatural,How I Met Your Mother,Gilmore Girls,Full House,iCarly,Scooby-Doo,The Vampire Diaries,Euphoria,Bluey,Love Island,Shameless,Riverdale,Criminal Minds,American Idol',alias=title,letter=True,clever='fleabag,the wire')
    an=collections.Counter();alt={}
    for r in csv.DictReader(open(G+'tidy_anime.csv',encoding='utf8',errors='replace')):
        if r['rating'].startswith('Rx')or r['genre']in('Hentai','Ecchi','Yaoi','Yuri'):an[r['name']]=-1e9;continue
        if an[r['name']]>=0:an[r['name']]=num(r['members']);alt[r['name']]=r['title_english']if r['title_english']not in('','NA')else''
    an={k:v for k,v in an.items()if v>2500}
    put('anime','screen','Name an anime',an,'Naruto,One Piece,Dragon Ball Z,Pokemon,Attack on Titan,Demon Slayer,My Hero Academia,Jujutsu Kaisen,Death Note,Hunter x Hunter,Sailor Moon,Bleach,Spirited Away,Haikyuu,Tokyo Ghoul,One Punch Man,Fullmetal Alchemist,Spy x Family,Chainsaw Man,Black Clover,Fairy Tail,JoJo\'s Bizarre Adventure,Cowboy Bebop,Your Name,My Neighbor Totoro,Blue Lock,Solo Leveling,Frieren,Vinland Saga,Mob Psycho 100',alias=lambda n:[alt.get(n,''),*title(alt.get(n,'')),*title(n)],letter=True)
    sm=collections.Counter()
    for r in T('2025-02-04','simpsons_script_lines.csv'):sm[r['raw_character_text']]+=1
    sm={k:v for k,v in sm.items()if k and not re.match(r'(?i)(man|woman|boy|girl|guy|kid|all|crowd|announcer|various|old|young|tv|#|\d)',k)}
    for r in T('2025-02-04','simpsons_characters.csv'):sm.setdefault(r['name'],0)
    put('simpsons','screen','Name a character from The Simpsons',sm,'Homer Simpson,Bart Simpson,Lisa Simpson,Marge Simpson,Maggie Simpson,Ned Flanders,Mr. Burns,Krusty the Clown,Moe Szyslak,Milhouse,Nelson Muntz,Principal Skinner,Sideshow Bob,Ralph Wiggum',alias=lambda n:[clean(n).split()[0]]if len(clean(n).split())>1 and len(clean(n).split()[0])>2 else[],cap=900)
    # ---- music
    song=collections.Counter();art=collections.Counter();by=collections.defaultdict(collections.Counter);sd=collections.defaultdict(collections.Counter);one=collections.Counter()
    def perf(p):return[y.strip()for y in re.split(r'(?i) feat\.? | featuring | with | & | and | x | \+ |, | / |\(',p)if y.strip(' )')]
    for src in('bb/data-out/hot100_archive_1958_2021.csv','bb/data-out/hot-100-current.csv'):
        for r in rd(src):
            d=r.get('chart_date')or r['chart_week'];pos=num(r.get('current_position')or r.get('current_week'),100);y=int(d[:4]);t=re.sub(r'\s*\((From|feat|with).*?\)','',r['title'],flags=re.I);w=(101-pos)**1.3*(3 if y>=2012 else 1.7 if y>=2000 else .9 if y>=1980 else .5)
            song[t]+=w;sd[y//10*10][t]+=w;p=r['performer']
            lead=re.split(r'(?i) feat\.? | featuring ',p)[0].strip()
            art[lead]+=w;by[lead][t]+=w
            if pos==1:one[t]+=w
            for q in perf(p)[:4]:
                if q!=lead:art[q.strip(' )')]+=w*.3
    for k in[k for k in art if len(perf(k))>1]:
        q=perf(k)
        if sum(art.get(x,0)>art[k]*.6 for x in q[:3])>1 or art.get(q[0],0)>art[k]:art.pop(k)
    bad={k for k in art if re.fullmatch(r'(?i)(the|his|her|orchestra|friends|cast|company|chorus|various.*|soundtrack.*)',k)};[art.pop(k)for k in bad]
    put('artist','music','Name a singer, rapper or band',art,'Taylor Swift,Drake,Beyonce,Michael Jackson,Ariana Grande,Billie Eilish,Kanye West,Justin Bieber,Bruno Mars,Rihanna,Eminem,The Beatles,Queen,Olivia Rodrigo,Sabrina Carpenter,Kendrick Lamar,Travis Scott,Post Malone,Lady Gaga,Katy Perry,Ed Sheeran,Bad Bunny,The Weeknd,Nicki Minaj,Cardi B,Morgan Wallen,SZA,Adele,Harry Styles,Selena Gomez',alias=lambda n:title(n),letter=True,clever='mitski,clairo')
    top='All I Want for Christmas Is You,Shake It Off,Thriller,Bohemian Rhapsody,Blinding Lights,Espresso,Bad Guy,Not Like Us,God\'s Plan,Uptown Funk,Shape of You,Old Town Road,Hey Ya!,Billie Jean,Rolling in the Deep,Firework,Baby,Drivers License,Anti-Hero,Humble.,Levitating,Flowers,As It Was,Mr. Brightside,Don\'t Stop Believin\',Hello,Happy,Stay,Say So,Birds of a Feather'
    put('song','music','Name a song',song,top,alias=title,letter=True)
    for d in range(1960,2030,10):put(f'song{d}','music',f'Name a song that was a hit in the {d}s',sd[d],alias=title)
    put('numberone','music','Name a song that reached number one in the US',one,alias=title)
    bykind('song','music','a song',sorted(song,key=lambda k:-song[k]))
    for a,q in{'Drake':'Drake','Taylor Swift':'Taylor Swift','The Beatles':'The Beatles','Eminem':'Eminem','Kanye West':'Kanye West','Justin Bieber':'Justin Bieber','Ariana Grande':'Ariana Grande','Rihanna':'Rihanna','Beyonce':'Beyonce','Kendrick Lamar':'Kendrick Lamar','Michael Jackson':'Michael Jackson','Elton John':'Elton John','Madonna':'Madonna','Elvis Presley':'Elvis Presley','Stevie Wonder':'Stevie Wonder','Post Malone':'Post Malone','The Weeknd':'The Weeknd','Travis Scott':'Travis Scott','Future':'Future','Lil Wayne':'Lil Wayne','Chris Brown':'Chris Brown','Nicki Minaj':'Nicki Minaj','Juice WRLD':'Juice WRLD','J. Cole':'J. Cole','Morgan Wallen':'Morgan Wallen','Billie Eilish':'Billie Eilish','Lil Baby':'Lil Baby','YoungBoy Never Broke Again':'YoungBoy Never Broke Again','Luke Combs':'Luke Combs','Bad Bunny':'Bad Bunny','SZA':'SZA','Tyler, The Creator':'Tyler, The Creator','Glee Cast':'the cast of Glee','Zach Bryan':'Zach Bryan','Lil Uzi Vert':'Lil Uzi Vert','Mariah Carey':'Mariah Carey','Lady Gaga':'Lady Gaga','Bruno Mars':'Bruno Mars','Olivia Rodrigo':'Olivia Rodrigo','Jay-Z':'Jay-Z','Usher':'Usher','Prince':'Prince','The Rolling Stones':'The Rolling Stones','Queen':'Queen'}.items():
        c=collections.Counter()
        for k,v in by.items():
            if clean(k)==clean(a):c+=v
        if a=='Taylor Swift':
            for r in T('2023-10-17','taylor_all_songs.csv'):c[re.sub(r'\s*[\(\[].*?[\)\]]','',r['track_name'])]+=1
        put('by-'+clean(a).replace(' ',''),'music',f'Name a song by {q}',c,alias=title,least=22)
    al=collections.Counter()
    for f in glob.glob(G+'bb/data-process/billboard200/*.csv')+[G+'bb/data-out/billboard-200-current.csv']:
        for r in csv.DictReader(open(f,encoding='utf8',errors='replace')):
            t=r.get('title')or r.get('Title')or r.get('album')or'';pos=num(r.get('current_week')or r.get('current_position')or r.get('rank')or r.get('position'),200);d=(r.get('chart_week')or r.get('chart_date')or r.get('date')or'1990')[:4];y=int(d)if d.isdigit()else 1990
            al[t]+=(201-pos)*(2.5 if y>=2010 else 1)
    for r in T('2024-05-07','rolling_stone.csv'):al[r['album']]+=60000
    put('album','music','Name an album',al,'1989,Thriller,Abbey Road,Rumours,25,Lemonade,Scorpion,Folklore,The Eminem Show,Sour,Graduation,Brat,Purple Rain,Midnights,Blonde,The Dark Side of the Moon,Nevermind,Back in Black,Views,Sweetener,Astroworld,GUTS,Igor,Utopia',alias=title,letter=True,cap=14000)
    pg=collections.defaultdict(collections.Counter)
    for r in T('2020-01-21','spotify_songs.csv'):pg[r['playlist_genre']][r['track_artist']]+=num(r['track_popularity'])
    know=lambda c,n=1:{k:(art.get(k,0)**.5+1)*(v**.5)for k,v in c.items()}
    alltr=collections.Counter()
    for c in pg.values():alltr+=c
    for g,q,tp in(('rap','a rapper or hip hop act','Drake,Eminem,Kanye West,Kendrick Lamar,Travis Scott,Nicki Minaj,Cardi B,Jay-Z,Snoop Dogg,2Pac,Lil Wayne,J. Cole,50 Cent,21 Savage,Tyler, The Creator,Future,Megan Thee Stallion,Playboi Carti,Juice WRLD,The Notorious B.I.G.'),('rock','a rock band or artist','Queen,The Beatles,Nirvana,AC/DC,Metallica,The Rolling Stones,Led Zeppelin,Green Day,KISS,Aerosmith,Journey,Guns N\' Roses,Foo Fighters,Red Hot Chili Peppers,Pink Floyd,Linkin Park'),('latin','a Latin music artist','Bad Bunny,Shakira,Daddy Yankee,Pitbull,J Balvin,Karol G,Ozuna,Maluma,Peso Pluma,Selena,Luis Fonsi,Enrique Iglesias,Marc Anthony,Jennifer Lopez'),('edm','a DJ or electronic act','Marshmello,Skrillex,Calvin Harris,David Guetta,Avicii,Diplo,Daft Punk,Zedd,Kygo,The Chainsmokers,deadmau5,Tiesto,DJ Khaled'),('r&b','an R&B or soul act','Beyonce,Usher,SZA,Rihanna,Alicia Keys,Whitney Houston,The Weeknd,Chris Brown,Mary J. Blige,Frank Ocean,Khalid,Marvin Gaye')):put('act-'+clean(g).replace('&',''),'music','Name '+q,know({k:v for k,v in pg[g].items()if v>=.62*alltr[k]}),tp.replace('Tyler, The Creator','Tyler The Creator'),alias=title,cap=900)
    cs=collections.Counter(r['song']for r in T('2019-12-24','christmas_songs.csv'))
    put('xmas-song','music','Name a Christmas song',cs,"All I Want for Christmas Is You,Jingle Bells,Silent Night,Last Christmas,Frosty the Snowman,Rudolph the Red-Nosed Reindeer,Santa Claus Is Comin' to Town,Jingle Bell Rock,Deck the Halls,Let It Snow,Joy to the World,The Twelve Days of Christmas,We Wish You a Merry Christmas,Feliz Navidad,Rockin' Around the Christmas Tree,White Christmas,O Holy Night,Winter Wonderland,Silver Bells,Baby It's Cold Outside,Holly Jolly Christmas,Carol of the Bells,Little Drummer Boy,Blue Christmas,The First Noel,Away in a Manger,Hark the Herald Angels Sing,O Come All Ye Faithful,God Rest Ye Merry Gentlemen,It's Beginning to Look a Lot Like Christmas,The Most Wonderful Time of the Year,Santa Baby,Sleigh Ride,Do You Hear What I Hear,What Child Is This,Up on the Housetop,Here Comes Santa Claus,I Saw Mommy Kissing Santa Claus,Mele Kalikimaka,You're a Mean One Mr Grinch,Dominick the Donkey,Grandma Got Run Over by a Reindeer,Have Yourself a Merry Little Christmas,I'll Be Home for Christmas,Christmas Time Is Here,Good King Wenceslas,O Little Town of Bethlehem,O Christmas Tree,We Three Kings,Wonderful Christmastime,Happy Xmas,Fairytale of New York,Run Rudolph Run,Angels We Have Heard on High,Do They Know It's Christmas,Please Come Home for Christmas,Christmas Wrapping,Underneath the Tree,Mistletoe,Santa Tell Me,In the Bleak Midwinter,Coventry Carol,The Holly and the Ivy,Once in Royal David's City,It Came Upon the Midnight Clear,Must Be Santa,Nuttin' for Christmas,All I Want for Christmas Is My Two Front Teeth,I Want a Hippopotamus for Christmas,Jolly Old Saint Nicholas,Over the River and Through the Woods,Here We Come A Wassailing,Ding Dong Merrily on High,Christmas in Hollis,Merry Christmas Darling,Step Into Christmas,Don't Shoot Me Santa,Little Saint Nick,Auld Lang Syne".replace("Hark the Herald Angels Sing","Hark the Herald Angels Sing"),alias=title)
    # ---- games
    vg=collections.Counter()
    for r in T('2021-03-16','games.csv'):vg[r['gamename']]=max(vg[r['gamename']],num(r['avg']))
    for r in T('2019-07-30','video_games.csv'):
        m=re.match(r'([\d,]+)',r['owners']or'');vg[r['game']]+=num(m[1].replace(',',''))/2000 if m and num(m[1].replace(',',''))>=20000 else .1
    out['+videogame']=[[clean(n),*[clean(a)for a in title(n)]]for n in sorted(vg,key=lambda k:-vg[k])if fine(n)and not re.search(r'(?i)playtest|demo|dlc|server|soundtrack|hentai|sex|anime girl|waifu|strip|nude|lust|erotic',n)and vg[n]>1][:16000]
    bg={r['name']:num(r['users_rated'])for r in T('2019-03-12','board_games.csv')}
    out['+boardgame']=[[clean(n),*[clean(a)for a in title(n)]]for n in sorted(bg,key=lambda k:-bg[k])if fine(n)]
    M=DB+'/n-minecraft-data/package/minecraft-data/data/pc/1.21.4/';mj=lambda k:[x['displayName']for x in json.load(open(M+k+'.json'))]
    ent=[x for x in json.load(open(M+'entities.json'))if x.get('type')not in('other','projectile')]
    put('mc-item','games','Name a Minecraft item or block',mj('items'),'Diamond,Dirt,Crafting Table,Diamond Sword,Iron Ingot,Stone,Obsidian,TNT,Torch,Chest,Bed,Furnace,Grass Block,Cobblestone,Diamond Pickaxe,Redstone,Gold Ingot,Emerald,Coal,Stick,Ender Pearl,Golden Apple,Elytra,Netherite Ingot,Bedrock,Glass,Oak Planks,Bow,Shield,Bucket,Apple,Bread,Anvil,Enchanting Table,Lapis Lazuli,Flint and Steel,Boat,Minecart,Wool,Sand,Gravel,Water Bucket,Lava Bucket,Arrow,Steak,Totem of Undying,Trident,Blaze Rod,Ender Chest,Beacon,Bookshelf',alias=lambda n:[n.replace('Oak ','').replace('Block of ','')+(' block'if'Block of'in n else'')]if re.match('Oak |Block of',n)else[],letter=True,clever='dragon egg,enchanted golden apple')
    put('mc-mob','games','Name a Minecraft mob',[x['displayName']for x in ent],'Creeper,Zombie,Skeleton,Enderman,Pig,Cow,Sheep,Chicken,Spider,Ender Dragon,Villager,Wolf,Slime,Witch,Ghast,Wither,Warden,Iron Golem,Cat,Horse,Blaze,Piglin,Zombified Piglin=Zombie Pigman,Silverfish,Drowned,Husk,Phantom,Bee,Fox,Panda,Axolotl,Bat,Squid,Pillager,Evoker,Vex,Ravager,Guardian,Elder Guardian,Shulker,Strider,Allay,Sniffer,Camel,Breeze'.replace('=Zombie Pigman',''))
    lol=json.load(open(DB+'/corp/data/games/League_of_legends_champion_names.json'));lol=next(v for v in(lol.values()if isinstance(lol,dict)else[lol])if isinstance(v,list)and len(v)>50)
    put('lol','games','Name a League of Legends champion',lol,"Jinx,Vi,Ahri,Teemo,Yasuo,Lux,Garen,Ekko,Zed,Darius,Ashe,Lee Sin,Miss Fortune,Ezreal,Caitlyn,Annie,Katarina,Akali,Jhin,Thresh,Viktor,Jayce,Singed,Warwick,Yone,Sett,Aphelios,Seraphine,Gwen,Viego,Akshan,Vex,Zeri,Renata Glasc,Bel'Veth,Nilah,K'Sante,Milio,Naafiri,Briar,Hwei,Smolder,Aurora,Ambessa,Mel,Samira,Lillia,Senna,Qiyana,Yuumi,Sylas,Neeko,Pyke,Kai'Sa,Zoe,Ornn,Kayn,Rakan,Xayah")
    av=collections.OrderedDict((r['name'],1)for r in T('2020-05-05','villagers.csv'))
    put('acnh','games','Name an Animal Crossing character',list(av),'Tom Nook,Isabelle,K.K. Slider,Raymond,Marshal,Timmy,Tommy,Celeste,Blathers,Judy,Bob,Ankha,Stitches,Beau,Lolly,Molly,Merengue,Sherb,Redd,Kicks,Label,Mabel,Sable,Gulliver,Brewster,Kapp\'n,Resetti,Zipper,Jingle,Pascal,Wisp,Flick,C.J.,Saharah,Leif,Orville,Wilbur,Daisy Mae,Pete,Phyllis,Tortimer',clever='raymond,ankha')
    PC='poke/data/v2/csv/';pn={r['pokemon_species_id']:r['name']for r in rd(PC+'pokemon_species_names.csv')if r['local_language_id']=='9'};ty={r['type_id']:r['name'].lower()for r in rd(PC+'type_names.csv')if r['local_language_id']=='9'};pt=collections.defaultdict(list)
    for r in rd(PC+'pokemon_types.csv'):pt[r['pokemon_id']].append(ty[r['type_id']])
    pk=[dict(species_id=r['id'],pokemon=pn[r['id']],generation_id=r['generation_id'],type_1=pt[r['id']][0],type_2=pt[r['id']][-1])for r in rd(PC+'pokemon_species.csv')]
    fam='pikachu charizard bulbasaur squirtle charmander eevee mewtwo jigglypuff snorlax gengar mew blastoise venusaur meowth psyduck magikarp gyarados raichu ditto lucario greninja dragonite vulpix ninetales machamp umbreon sylveon espeon vaporeon jolteon flareon lugia rayquaza garchomp piplup cubone mimikyu gardevoir arceus togepi onix alakazam articuno zapdos moltres wobbuffet geodude zubat pidgey rattata caterpie butterfree pidgeot arcanine growlithe lapras scyther ponyta rapidash slowpoke diglett mudkip torchic treecko blaziken chikorita cyndaquil totodile typhlosion tyranitar scizor absol metagross froakie fennekin rowlet litten popplio grookey scorbunny sobble cinderace fuecoco sprigatito quaxly bidoof chimchar turtwig infernape dialga palkia giratina zekrom reshiram charmeleon wartortle ivysaur sandshrew oddish tentacool voltorb electrode magnemite jynx lickitung chansey tangela kangaskhan horsea seadra goldeen staryu starmie pinsir tauros aerodactyl porygon omanyte kabuto dratini dragonair pichu cleffa igglybuff marill sudowoodo hoothoot ampharos mareep'.split()
    pr={n:i for i,n in enumerate(fam)};nm=lambda r:r['pokemon'];pr={clean(k):v for k,v in pr.items()};po=sorted({nm(r):r for r in pk}.values(),key=lambda r:(pr.get(clean(nm(r)),999),num(r['species_id'])))
    strip=lambda n:[re.sub(r'-(normal|land|altered|plant|incarnate|ordinary|aria|male|female|red-striped|standard|average|50|baile|midday|solo|red-meteor|disguised|amped|ice|full-belly|single-strike|family-of-four|green-plumage|zero|curly|two-segment|shield|natural|neutral|confined).*$','',n)]
    for t in'normal fire water grass electric ice fighting poison ground flying psychic bug rock ghost dragon dark steel fairy'.split():put('pk-'+t,'games',f'Name a {t.capitalize()} type Pokemon'.replace('a Ice','an Ice').replace('a Electric','an Electric'),[strip(nm(r))[0]for r in po if t in(r['type_1'],r['type_2'])])
    REG='Kanto Johto Hoenn Sinnoh Unova Kalos Alola Galar Paldea'.split()
    for i,g in enumerate(REG,1):put(f'pk-gen{i}','games',f'Name a Pokemon first found in {g} (generation {i})',[strip(nm(r))[0]for r in po if num(r['generation_id'])==i])
    P2=lambda f:[r['name']for r in rd('poke/data/v2/csv/'+f)if r['local_language_id']=='9']
    put('pk-move','games','Name a Pokemon move',P2('move_names.csv'),'Thunderbolt,Tackle,Splash,Hyper Beam,Flamethrower,Hydro Pump,Solar Beam,Scratch,Quick Attack,Ember,Water Gun,Surf,Cut,Fly,Earthquake,Thunder,Vine Whip,Razor Leaf,Bite,Growl,Tail Whip,Fire Blast,Ice Beam,Psychic,Shadow Ball,Dragon Claw,Iron Tail,Volt Tackle,Metronome,Protect',letter=True)
    put('pk-ability','games','Name a Pokemon ability',P2('ability_names.csv'),'Levitate,Static,Overgrow,Blaze,Torrent,Intimidate,Sturdy,Swift Swim,Wonder Guard,Pressure,Flash Fire,Truant,Speed Boost,Drought,Drizzle,Huge Power,Protean,Prankster',least=40)
    put('pk-item','games','Name an item from the Pokemon games',P2('item_names.csv'),'Poke Ball,Master Ball,Great Ball,Ultra Ball,Potion,Rare Candy,Revive,Super Potion,Max Revive,Bicycle,Fire Stone,Water Stone,Thunder Stone,Moon Stone,Escape Rope,Repel,Leftovers,Oran Berry,Antidote,Full Restore,Old Rod,Everstone,Exp. Share,Town Map,Running Shoes,Poke Flute,Choice Band,Focus Sash,Life Orb',cap=1600)
    sp={r['name']:-num(r['level'])for r in T('2024-12-17','spells.csv')}
    put('dnd-spell','games','Name a Dungeons and Dragons spell',sp,'Fireball,Magic Missile,Mage Hand,Cure Wounds,Eldritch Blast,Wish,Lightning Bolt,Healing Word,Invisibility,Shield,Fly,Misty Step,Counterspell,Vicious Mockery,Detect Magic,Prestidigitation,Haste,Polymorph,Guidance,Speak with Animals,Chain Lightning,Fire Bolt',clever='power word kill,tasha\'s hideous laughter')
    mo={r['name']:Z(clean(r['name']),'en')for r in T('2025-05-27','monsters.csv')}
    mo=[n for n in mo if not re.search(r'[\d()]',n)]
    put('dnd-monster','games','Name a monster from Dungeons and Dragons',mo,'Goblin,Beholder,Mind Flayer,Dragon,Troll,Orc,Owlbear,Mimic,Gelatinous Cube,Kobold,Skeleton,Zombie,Lich,Vampire,Giant Spider,Ogre,Werewolf,Hydra,Basilisk,Gnoll,Tarrasque,Wolf,Cultist,Bandit,Displacer Beast',clever='beholder,tarrasque')
    op=collections.Counter(re.split(r':|\||#',r['opening_name'])[0].strip()for r in T('2024-10-01','chess.csv'))
    put('chess-open','games','Name a chess opening',op,"Queen's Gambit,Sicilian Defense,King's Gambit,Italian Game,London System,French Defense,Caro-Kann Defense,Ruy Lopez,Scotch Game,Vienna Game,English Opening,Scandinavian Defense",alias=lambda n:[re.sub(r' (Defense|Game|Opening|Attack|System)$','',n)],clever='bongcloud,fried liver attack')
    em=json.load(open(DB+'/n-unicode-emoji-json/package/data-by-emoji.json'));em=[v['name']for v in em.values()if':'not in v['name']and v['group']not in('Flags','Symbols')]
    put('emoji','things','Name an emoji',em,'laughing=crying laughing,smiley face,heart,thumbs up,skull,fire,crying face,poop,kiss,wink,sunglasses,clown,ghost,eyes,100,praying hands=pray,middle heart,rocket,party popper,peach,eggplant'.replace('=crying laughing','').replace('=pray','').replace(',middle heart','').replace(',peach,eggplant',',pizza,monkey covering its eyes,upside down smile,nerd face,thinking face,cowboy,alien,robot,unicorn'),x='emoji,the')
    # ---- sport
    W=lambda y,lo,hi:1+3*max(0,min(1,(y-lo)/(hi-lo)))
    nba=collections.Counter()
    for r in rd('f38/nba-raptor/historical_RAPTOR_by_player.csv'):nba[r['player_name']]+=max(0,num(r['war_total']))*W(int(r['season']),1990,2018)+num(r['mp'])/3000
    for n in re.findall(r'\[\d+, ".*?", ".*?", "(.*?)", (?:True|False)\]',open(G+'nba/src/nba_api/stats/library/data.py',encoding='utf8').read()):nba.setdefault(n,0)
    act=set(re.findall(r'\[\d+, ".*?", ".*?", "(.*?)", True\]',open(G+'nba/src/nba_api/stats/library/data.py',encoding='utf8').read()))
    for n in act:nba[n]+=2
    put('nba','sports','Name an NBA player',nba,'LeBron James,Michael Jordan,Stephen Curry,Kobe Bryant,Kevin Durant,Shaquille O\'Neal,Giannis Antetokounmpo,James Harden,Luka Doncic,Magic Johnson,Larry Bird,Kyrie Irving,Anthony Edwards,Ja Morant,Nikola Jokic,Jayson Tatum,Victor Wembanyama,Russell Westbrook,Allen Iverson,Dwyane Wade,Kawhi Leonard,Joel Embiid,Damian Lillard,Devin Booker,Scottie Pippen,Dennis Rodman,Tim Duncan,Charles Barkley,Kareem Abdul-Jabbar,Wilt Chamberlain',alias=surname(),letter=True)
    nfl=collections.Counter()
    for r in rd('extra/nfl_season.csv'):
        if r['season_type']in('REG','REGPOST','REG+POST'):nfl[r['player_display_name']]+=max(0,num(r.get('fantasy_points_ppr')))*W(int(r['season']),2005,2022)/60
    for r in rd('extra/nfl_players.csv'):
        n=r['display_name'];ye=num(r['last_season']);nfl[n]+=num(r['years_of_experience'])*.25+(1 if ye>=2024 else 0)
    put('nfl','sports','Name an NFL player',nfl,'Tom Brady,Patrick Mahomes,Travis Kelce,Aaron Rodgers,Peyton Manning,Lamar Jackson,Josh Allen,Joe Burrow,Jalen Hurts,Justin Jefferson,Odell Beckham Jr.,Tyreek Hill,Saquon Barkley,Derrick Henry,CeeDee Lamb,Dak Prescott,Eli Manning,Joe Montana,Jerry Rice,Emmitt Smith,Walter Payton,Barry Sanders,Randy Moss,Ray Lewis,Drew Brees,Deion Sanders,Lawrence Taylor,Christian McCaffrey,T.J. Watt,Micah Parsons,Brett Favre,Dan Marino,John Elway,Troy Aikman,Terry Bradshaw,Joe Namath,Marshawn Lynch,Rob Gronkowski,Michael Strahan,Tony Romo,Terrell Owens,Michael Vick,Cam Newton',alias=surname(),letter=True,cap=14000)
    mlb=collections.Counter()
    for r in rd('f38/mlb-quasi-win-shares/quasi_winshares.csv'):mlb[r['name_common']]+=max(0,num(r['quasi_ws']))*W(int(num(r['year_ID'])),1960,2015)
    put('mlb','sports','Name a baseball player',mlb,'Babe Ruth,Shohei Ohtani,Aaron Judge,Mike Trout,Derek Jeter,Jackie Robinson,Alex Rodriguez,Barry Bonds,Mookie Betts,Bryce Harper,Ken Griffey Jr.,Lou Gehrig,Hank Aaron,Willie Mays,Mickey Mantle,Albert Pujols,Clayton Kershaw,David Ortiz,Ronald Acuna Jr.,Juan Soto,Joe DiMaggio,Cal Ripken Jr.,Nolan Ryan,Pete Rose,Fernando Tatis Jr.,Ty Cobb,Yogi Berra,Randy Johnson,Mariano Rivera,Jose Altuve',alias=surname(),letter=True)
    nhl=collections.Counter()
    for r in T('2024-01-09','nhl_rosters.csv'):nhl[r['first_name']+' '+r['last_name']]+=W(int(r['season'][:4]),1985,2020)
    put('nhl','sports','Name a hockey player',nhl,'Wayne Gretzky,Sidney Crosby,Alex Ovechkin,Connor McDavid,Bobby Orr,Mario Lemieux,Auston Matthews,Gordie Howe,Patrick Kane,Nathan MacKinnon,Jaromir Jagr,Mark Messier,Patrick Roy,Martin Brodeur,Henrik Lundqvist,Steven Stamkos,Evgeni Malkin,Carey Price,Connor Bedard,Leon Draisaitl,Cale Makar,Jack Hughes,Quinn Hughes',alias=surname(),cap=9000)
    f1=collections.Counter();dn={r['driverId']:r['forename']+' '+r['surname']for r in T('2021-09-07','drivers.csv')}
    for r in T('2021-09-07','results.csv'):f1[dn[r['driverId']]]+=1+num(r['points'])*.5
    put('f1','sports','Name a Formula 1 driver',f1,'Lewis Hamilton,Max Verstappen,Charles Leclerc,Lando Norris,Daniel Ricciardo,Michael Schumacher,Sebastian Vettel,Fernando Alonso,Carlos Sainz,Ayrton Senna,George Russell,Oscar Piastri,Sergio Perez,Pierre Gasly,Yuki Tsunoda,Lance Stroll,Kimi Raikkonen,Alex Albon,Logan Sargeant,Franco Colapinto,Oliver Bearman,Kimi Antonelli,Isack Hadjar,Liam Lawson,Gabriel Bortoleto,Jack Doohan,Zhou Guanyu,Nico Hulkenberg,Esteban Ocon,Valtteri Bottas',alias=surname())
    oly=collections.Counter()
    for r in T('2021-07-27','olympics.csv'):
        if r['medal']in('Gold','Silver','Bronze'):
            w=re.sub(r'\(.*?\)|".*?"|-\)|, (Jr|Sr|II|III|IV)\.?','',r['name']).split()
            if len(w)>1:oly[w[0]+' '+w[-1]]+={'Gold':3,'Silver':2,'Bronze':1}[r['medal']]*W(int(r['year']),1950,2012)
    put('olympian','sports','Name somebody who won an Olympic medal',oly,'Michael Phelps,Simone Biles,Usain Bolt,Katie Ledecky,Shaun White,LeBron James,Gabby Douglas,Lindsey Vonn,Serena Williams,Carl Lewis,Jesse Owens,Mark Spitz,Apolo Ohno,Michael Johnson,Sha\'Carri Richardson,Noah Lyles,Suni Lee,Aly Raisman,Nastia Liukin,Shawn Johnson,Allyson Felix,Chloe Kim,Mikaela Shiffrin,Caitlyn Jenner,Muhammad Ali,Michael Jordan,Kobe Bryant,Stephen Curry,Nadia Comaneci,Jackie Joyner-Kersee,Ryan Lochte,Caeleb Dressel,Ilona Maher,Snoop Dogg'.replace(',Snoop Dogg',''),alias=surname(),cap=20000)
    uf=collections.Counter()
    for r in T('2026-07-07','ufc_athletes.csv'):uf[r['name']]+=num(r['sig_strikes_landed'])+num(r.get('wins'))*40
    put('ufc','sports','Name a UFC or MMA fighter',uf,'Conor McGregor,Khabib Nurmagomedov,Jon Jones,Ronda Rousey,Israel Adesanya,Nate Diaz,Alex Pereira,Islam Makhachev,Max Holloway,Dustin Poirier,Francis Ngannou,Amanda Nunes,Anderson Silva,Georges St-Pierre,Daniel Cormier,Sean O\'Malley,Jorge Masvidal,Kamaru Usman,Charles Oliveira,Brock Lesnar,Ilia Topuria,Sean Strickland,Khamzat Chimaev,Tony Ferguson,Jose Aldo',alias=surname())
    sl=collections.Counter(r['name']for r in csv.DictReader(open(G+'grand_slams.csv')))
    put('tennis','sports','Name a tennis player who has won a Grand Slam',sl,'Serena Williams,Roger Federer,Rafael Nadal,Novak Djokovic,Coco Gauff,Venus Williams,Naomi Osaka,Carlos Alcaraz,Andre Agassi,Billie Jean King,Maria Sharapova,Pete Sampras,John McEnroe,Arthur Ashe,Jannik Sinner,Iga Swiatek,Aryna Sabalenka,Emma Raducanu,Daniil Medvedev,Ashleigh Barty,Andy Murray,Bjorn Borg,Steffi Graf,Martina Navratilova,Jimmy Connors,Chris Evert,Madison Keys,Elena Rybakina,Marketa Vondrousova,Barbora Krejcikova,Dominic Thiem,Sofia Kenin,Bianca Andreescu,Simona Halep',alias=surname())
    cl={}
    import html
    for r in rd('foot/other/teams.csv'):
        if re.match(r'(ENG|ESP|GER|ITA|FRA|USA|NED|POR|SCO|BRA|ARG|MEX|TUR|BEL|AUS|JPN|SUI|AUT|GRE|DEN|SWE|NOR|RUS|UKR|IRL|WAL|KSA|CHN|COL|CHI|URU|KOR|RSA)',r['LeagueCode']):cl[html.unescape(r['Name'])]=0
    put('soccerclub','sports','Name a soccer club',cl,'Real Madrid,Barcelona,Manchester United,Liverpool,Arsenal,Chelsea,Manchester City,Paris Saint-Germain,Inter Miami,Bayern Munich,Juventus,AC Milan,Tottenham Hotspur,Borussia Dortmund,LA Galaxy,Inter Milan,Ajax,Atletico Madrid,Everton,Newcastle United,Aston Villa,West Ham United,Leicester City,Napoli,Roma,Seattle Sounders,Atlanta United,Wrexham,Benfica,Porto,Celtic,Rangers,Leeds United,Boca Juniors,River Plate,Santos,Flamengo,Club America,Chivas,Al Nassr,Wolverhampton Wanderers,Brighton,Crystal Palace,Fulham,Nottingham Forest,Burnley,Southampton,Brentford,Bournemouth,Lyon,Marseille,Monaco,Sevilla,Valencia,Villarreal,Real Sociedad,Athletic Bilbao,Real Betis,Lazio,Atalanta,Fiorentina,RB Leipzig,Bayer Leverkusen,Eintracht Frankfurt,Schalke 04,Galatasaray,Fenerbahce,Besiktas,PSV,Feyenoord,Sporting CP,Anderlecht,Club Brugge,Olympiacos,Shakhtar Donetsk,Zenit,Red Star Belgrade,Dinamo Zagreb,LAFC,New York City FC,New York Red Bulls,DC United,Columbus Crew,Portland Timbers,Orlando City,Austin FC,FC Cincinnati,Nashville SC,Philadelphia Union,Toronto FC,Vancouver Whitecaps,Chicago Fire,Houston Dynamo,Minnesota United,Real Salt Lake,San Jose Earthquakes,Sporting Kansas City,Colorado Rapids,FC Dallas,CF Montreal,New England Revolution,Charlotte FC,St. Louis City,Tigres,Monterrey,Cruz Azul,Pumas,Toluca,Sunderland,Sheffield United,Derby County,Millwall,Ipswich Town,Norwich City,Watford,Stoke City,Blackburn Rovers,Queens Park Rangers,Birmingham City,Cardiff City,Swansea City,Middlesbrough,Portsmouth,Bolton Wanderers,Accrington Stanley,Plymouth Argyle,Forest Green Rovers,Hearts,Hibernian,Aberdeen,Corinthians,Palmeiras,Sao Paulo,Gremio,Internacional,Penarol,Nacional,Colo Colo,Al Hilal,Al Ittihad,Al Ahly,Zamalek,Kaizer Chiefs,Orlando Pirates,Esperance,Vissel Kobe,Urawa Red Diamonds,Ulsan,Jeonbuk,Guangzhou,Melbourne Victory,Sydney FC',alias=lambda n:[re.sub(r'^(FC|AC|CF|AS|SC|RB|Real|Sporting) | (FC|CF|SC|AFC|United|City|Hotspur|Town|Wanderers|Rovers|County)$','',n)if not re.match(r'(Manchester|Sheffield|Real Madrid|Bristol|Inter)',n)else'']+({'Manchester United':['man u','man united'],'Manchester City':['man city'],'Paris Saint-Germain':['psg'],'Tottenham Hotspur':['spurs'],'Inter Milan':['internazionale']}.get(n,[])))
    teams=[]
    for k in('nfl','nba','mlb','nhl'):
        j=json.load(open(f'{DB}/corp/data/sports/{k}_teams.json'));l=next(v for v in j.values()if isinstance(v,list)and len(v)>20);teams+=[x if isinstance(x,str)else x.get('name')or' '.join(x.values())for x in l]
    nick=lambda n:(lambda w:[w[-1]if w[-1]not in('Sox','Jays','Wings','Leafs','Jackets','Knights','Blazers')else' '.join(w[-2:])])(n.split())
    fix={'Washington Redskins':'Washington Commanders','Washington Football Team':'Washington Commanders','Cleveland Indians':'Cleveland Guardians','Oakland Raiders':'Las Vegas Raiders','San Diego Chargers':'Los Angeles Chargers','St. Louis Rams':'Los Angeles Rams','Phoenix Coyotes':'Utah Mammoth','Arizona Coyotes':'Utah Mammoth'}
    teams=[fix.get(t,t)for t in teams if t]
    wn="Las Vegas Aces,New York Liberty,Indiana Fever,Seattle Storm,Phoenix Mercury,Minnesota Lynx,Chicago Sky,Connecticut Sun,Atlanta Dream,Washington Mystics,Dallas Wings,Los Angeles Sparks,Golden State Valkyries".split(',')
    put('proteam','sports','Name a pro team from the NFL, NBA, WNBA, MLB or NHL',teams+['Seattle Kraken','Vegas Golden Knights']+wn,'Dallas Cowboys,Los Angeles Lakers,New York Yankees,Kansas City Chiefs,Chicago Bulls,Golden State Warriors,New England Patriots,Boston Celtics,Philadelphia Eagles,Los Angeles Dodgers,Green Bay Packers,Miami Heat,Boston Red Sox,San Francisco 49ers,Pittsburgh Steelers,Chicago Bears,Chicago Cubs,New York Knicks,New York Giants,Buffalo Bills',alias=nick,letter=True)
    put('f1circuit','sports','Name a Formula 1 race track',[r['name']for r in T('2021-09-07','circuits.csv')],'Circuit de Monaco,Silverstone Circuit,Autodromo Nazionale di Monza,Circuit de Spa-Francorchamps,Suzuka Circuit,Circuit of the Americas,Yas Marina Circuit,Miami International Autodrome,Las Vegas Strip Street Circuit,Marina Bay Street Circuit,Jeddah Corniche Circuit,Baku City Circuit',alias=lambda n:[re.sub(r'(?i)^(circuit (de |of |park )?|autodromo (nazionale di |internazionale )?|autódromo .*? )| (international |street |grand prix |city )?(circuit|speedway|raceway|autodrome)$','',n)],least=40)
    # ---- books
    bk=collections.Counter();au=collections.Counter();bid={}
    def bt(t):return re.sub(r'\s*\([^()]*#.*?\)|\s*\([^()]*\)\s*$','',t).strip()
    for r in rd('books/books.csv'):
        t=bt(r['title']);v=num(r['ratings_count']);bk[t]+=v;bid[r['goodreads_book_id']]=t
        for a in r['authors'].split(', ')[:1]:au[a]+=v
    top="Harry Potter and the Sorcerer's Stone,The Hunger Games,Twilight,The Great Gatsby,To Kill a Mockingbird,The Bible,Diary of a Wimpy Kid,The Cat in the Hat,Charlotte's Web,Percy Jackson and the Lightning Thief=The Lightning Thief,Romeo and Juliet,The Outsiders,Holes,Wonder,Of Mice and Men,Lord of the Flies,1984,Animal Farm,The Hobbit,The Lord of the Rings,Green Eggs and Ham,The Fault in Our Stars,Divergent,Captain Underpants,Goodnight Moon,The Very Hungry Caterpillar,Moby-Dick,Frankenstein,Dracula,The Giver,Magic Tree House,Junie B. Jones,Hatchet,It Ends with Us,A Court of Thorns and Roses,Fourth Wing,The Summer I Turned Pretty,Dog Man,Night,Fahrenheit 451".replace('=The Lightning Thief','')
    put('book','culture','Name a book',bk,top,alias=title,letter=True,clever='infinite jest,house of leaves')
    put('author','people','Name an author',au,'J.K. Rowling,Dr. Seuss,Stephen King,William Shakespeare,Suzanne Collins,Rick Riordan,Jeff Kinney,Roald Dahl,Colleen Hoover,Mark Twain,Edgar Allan Poe,Jane Austen,J.R.R. Tolkien,George Orwell,John Green,Ernest Hemingway,Charles Dickens,F. Scott Fitzgerald,Harper Lee,Shel Silverstein,Agatha Christie,Maya Angelou,C.S. Lewis,Judy Blume,John Steinbeck,Lemony Snicket,James Patterson,R.L. Stine,Beverly Cleary,Dav Pilkey',alias=surname(),letter=True,clever='haruki murakami,sylvia plath')
    tg={r['tag_id']:r['tag_name']for r in rd('books/tags.csv')};bt2=collections.defaultdict(lambda:collections.defaultdict(int))
    want={'fantasy':'a fantasy book','young-adult':'a young adult book','ya':'','picture-books':"a picture book",'childrens':"a children's book",'children-s':'','classics':'a classic novel','mystery':'a mystery or detective book','science-fiction':'a science fiction book','sci-fi':'','non-fiction':'a nonfiction book','nonfiction':'','historical-fiction':'a historical novel','graphic-novels':'a graphic novel or comic','comics':'','manga':'','horror':'a horror book','dystopian':'a dystopian book','dystopia':'','memoir':'a memoir or autobiography','biography':'','plays':'a play','poetry':'a book of poems','humor':'a funny book'};same={'ya':'young-adult','children-s':'childrens','sci-fi':'science-fiction','nonfiction':'non-fiction','comics':'graphic-novels','manga':'graphic-novels','dystopia':'dystopian','biography':'memoir'}
    tot=collections.Counter()
    for r in rd('books/book_tags.csv'):
        t=tg.get(r['tag_id']);c=int(num(r['count']));tot[r['goodreads_book_id']]=max(tot[r['goodreads_book_id']],c if t not in('to-read','currently-reading','favorites','owned','books-i-own')else 0)
        if t in want:bt2[same.get(t,t)][r['goodreads_book_id']]+=c
    for k,q in want.items():
        if q:put('book-'+k,'culture','Name '+q,{bid[b]:bk[bid[b]]for b,c in bt2[k].items()if b in bid and c>=max(30,tot[b]*.22)},alias=title)
    # ---- people
    nmz=collections.defaultdict(collections.Counter)
    for f in('england_wales_names.csv','scotland_names.csv','ni_names.csv'):
        for r in T('2026-06-16',f):nmz[r['Sex'][:1].upper()][r['Name'].title()]+=num(r['Number'])*(1 if int(num(r['Year']))<2005 else 1.3)
    us_g='Emma,Olivia,Ava,Sophia,Isabella,Mia,Charlotte,Emily,Madison,Abigail,Sarah,Hannah,Ashley,Jessica,Elizabeth,Samantha,Lauren,Grace,Chloe,Taylor';us_b='Liam,Noah,James,Michael,Jacob,John,William,Ethan,Daniel,David,Matthew,Joseph,Ryan,Christopher,Andrew,Joshua,Tyler,Jack,Logan,Alexander'
    G1=dict(nmz.get('G')or nmz.get('F')or{});B1=dict(nmz.get('B')or nmz.get('M')or{})
    put('girlname','people',"Name a girl's name",{k:v for k,v in G1.items()if v>=12 and v>B1.get(k,0)*.25},us_g,letter=True);put('boyname','people',"Name a boy's name",{k:v for k,v in B1.items()if v>=12 and v>G1.get(k,0)*.25},us_b,letter=True)
    put('surname','people','Name a last name',[r['name'].title()for r in rd('f38/most-common-name/surnames.csv')],letter=True,cap=30000,clever='null,wojciechowski')
    put('unisex','people','Name a name that is given to both boys and girls',[r['name']for r in rd('f38/unisex-names/unisex_names_table.csv')if num(r['gap'])<.5],'Taylor,Alex,Jordan,Riley,Charlie,Sam,Avery,Casey,Morgan,Jamie,Quinn,Blake,Parker,Peyton,Skylar,Cameron,Dylan,Logan,Finley,Rowan')
    nob=collections.OrderedDict((r['full_name'],1)for r in T('2019-05-14','nobel_winners.csv')if r['laureate_type']!='Organisation')
    put('nobel','people','Name a Nobel Prize winner',sorted(nob,key=lambda n:-Z(clean(n).split()[-1],'en')if len(clean(n).split())<4 else 0),'Albert Einstein,Marie Curie,Martin Luther King Jr.,Barack Obama,Malala Yousafzai,Nelson Mandela,Mother Teresa,Ernest Hemingway,Theodore Roosevelt,Bob Dylan,Jimmy Carter,Winston Churchill,Dalai Lama,Toni Morrison,Woodrow Wilson,Desmond Tutu,John Steinbeck,Richard Feynman,Niels Bohr,Alexander Fleming,Francis Crick,James Watson,Elie Wiesel,Rudyard Kipling,Linus Pauling,Kofi Annan,Mikhail Gorbachev,Al Gore,William Golding,Gabriel Garcia Marquez',alias=surname(),clever='bob dylan,malala')
    ast=collections.Counter()
    for r in T('2020-07-14','astronauts.csv'):
        w=[x.strip()for x in r['name'].split(',')];ast[((w[1].split()[0]+' ')if len(w)>1 else'')+w[0]]+=1
    put('astronaut','people','Name an astronaut or cosmonaut',ast,'Neil Armstrong,Buzz Aldrin,Sally Ride,John Glenn,Yuri Gagarin,Mae Jemison,Chris Hadfield,Scott Kelly,Alan Shepard,Jim Lovell,Michael Collins,Valentina Tereshkova,Christa McAuliffe,Katy Perry,Peggy Whitson,Christina Koch,Jessica Meir,Gus Grissom,Ellen Ochoa,Tim Peake,Mark Kelly,Kalpana Chawla,Judith Resnik,Suni Williams,Butch Wilmore'.replace('Katy Perry,',''),alias=surname())
    er=[r['name']for r in T('2019-08-13','emperors.csv')]
    put('romanemp','people','Name a Roman emperor',er,'Julius Caesar,Augustus,Nero,Caligula,Marcus Aurelius,Hadrian,Trajan,Claudius,Constantine,Tiberius,Commodus,Vespasian,Titus,Antoninus Pius,Diocletian'.replace('Julius Caesar,',''),least=40)
    def wi(w,p,d=99):
        r=[]
        try:f=find(w,p)
        except Exception:f=[]
        for o in f[:1]:
            for s in[o]+list(hypo(o)):
                for c in inst.get(s,[]):r.append(S[c][0])
        return r
    fam=lambda ns:max(Z(clean(n),'en')-(.6 if' 'not in clean(n)and Z(clean(n),'en')>4.3 else 0)for n in ns)
    def people(sid,q,pairs,top,theme='people'):
        rows={};al={}
        for w,p in pairs:
            for ns in wi(w,p):
                full=max(ns,key=lambda n:(len(n.split())>1,-len(n)));rows[full]=fam(ns);al[full]=[n for n in ns]
        put(sid,theme,q,rows,top,alias=lambda n,s=surname():[*al.get(n,[]),*s(n)])
    people('painter','Name a painter or artist',[('painter','artist who paints'),('sculptor','')],'Vincent van Gogh,Leonardo da Vinci,Pablo Picasso,Michelangelo,Claude Monet,Frida Kahlo,Salvador Dali,Andy Warhol,Bob Ross,Banksy,Jackson Pollock,Rembrandt,Georgia O\'Keeffe,Edvard Munch,Raphael,Donatello,Johannes Vermeer,Gustav Klimt,Henri Matisse,Grant Wood,Norman Rockwell,Edward Hopper,Keith Haring,Jean-Michel Basquiat,Yayoi Kusama,Sandro Botticelli,Paul Cezanne,Edgar Degas,Rene Magritte,Wassily Kandinsky,Piet Mondrian,Hokusai,Kara Walker,Kehinde Wiley,Mary Cassatt')
    tate=collections.Counter(', '.join(reversed([x.strip()for x in r['artist'].split(',')])).replace(', ',' ')for r in T('2021-01-12','artwork.csv'))
    if'painter'in out:
        have={x for r in out['painter']['rows']for x in r}
        out['painter']['rows']+=[[clean(n)]for n,_ in tate.most_common(3200)if fine(n)and clean(n)not in have and' 'in n and not re.search(r'(?i)british|school|after|manner|attributed|circle|unknown',n)]
    people('composer','Name a composer of classical music',[('composer','')],'Ludwig van Beethoven,Wolfgang Amadeus Mozart,Johann Sebastian Bach,Pyotr Tchaikovsky,Frederic Chopin,Antonio Vivaldi,John Williams,Claude Debussy,George Frideric Handel,Hans Zimmer,Richard Wagner,Johannes Brahms,Joseph Haydn,Franz Schubert,Franz Liszt,Giuseppe Verdi,Sergei Rachmaninoff,Igor Stravinsky,Philip Glass,Koji Kondo')
    people('explorer','Name an explorer',[('explorer','')],'Christopher Columbus,Dora the Explorer,Marco Polo,Ferdinand Magellan,Lewis and Clark,Vasco da Gama,Neil Armstrong,Amerigo Vespucci,Hernan Cortes,Francisco Pizarro,Ponce de Leon,Jacques Cousteau,Ernest Shackleton,Sacagawea,Leif Erikson,Henry Hudson,James Cook,Hernando de Soto,Francis Drake,Roald Amundsen,Matthew Henson,Robert Peary,Zheng He,Ibn Battuta,Gertrude Bell,Mungo Park,Vitus Bering,Abel Tasman,John Cabot,Jacques Cartier,Samuel de Champlain,Robert Falcon Scott,Edmund Hillary,Tenzing Norgay,Daniel Boone,Meriwether Lewis,William Clark,David Livingstone,Henry Morton Stanley,Walter Raleigh')
    people('philosopher','Name a philosopher',[('philosopher','')],'Socrates,Plato,Aristotle,Confucius,Friedrich Nietzsche,Immanuel Kant,Karl Marx,Rene Descartes,John Locke,Jean-Jacques Rousseau,Voltaire,Thomas Hobbes,Marcus Aurelius,Seneca,Diogenes,Lao Tzu,Jean-Paul Sartre,Simone de Beauvoir,Albert Camus,David Hume,Baruch Spinoza,Epicurus,Epictetus,Soren Kierkegaard,Ludwig Wittgenstein,John Stuart Mill,Hannah Arendt,Michel Foucault,Machiavelli,Thomas Aquinas,Saint Augustine,Arthur Schopenhauer,Georg Hegel,Martin Heidegger,Zhuangzi,Mencius,Avicenna,Averroes,Judith Butler,Cornel West,W. E. B. Du Bois,Blaise Pascal,Ayn Rand,Jeremy Bentham,Peter Singer,Slavoj Zizek')
    people('writer','Name a poet or playwright',[('poet','writer of poems'),('dramatist','')],'William Shakespeare,Edgar Allan Poe,Robert Frost,Emily Dickinson,Maya Angelou,Shel Silverstein,Langston Hughes,Dr. Seuss,Walt Whitman,Homer,Dante Alighieri,Sylvia Plath,Oscar Wilde,Amanda Gorman,T. S. Eliot,Lin-Manuel Miranda,Arthur Miller,Tennessee Williams,John Keats,Lord Byron,Rumi,Pablo Neruda,E. E. Cummings,Sophocles,Robert Burns,Rupi Kaur')
    people('leader','Name a king, queen, emperor or other ruler from history',[('sovereign',''),('king',''),('queen',''),('emperor',''),('statesman','')],'Queen Elizabeth II,Cleopatra,Julius Caesar,King Tut,Alexander the Great,Napoleon,King Henry VIII,Genghis Khan,Queen Victoria,King George III,Marie Antoinette,Charlemagne,King Charles III,Louis XIV,Nero,Catherine the Great,Ivan the Terrible,Attila the Hun,Queen Nefertiti,King Arthur,Montezuma,Ramses II,Kublai Khan,Peter the Great,Suleiman the Magnificent,William the Conqueror,Mansa Musa,Haile Selassie,Mary Queen of Scots,Tsar Nicholas II')
    people('general','Name a military leader from history',[('general officer',''),('military leader',''),('commander','')],'George Washington,Napoleon Bonaparte,Ulysses S. Grant,Robert E. Lee,Alexander the Great,Julius Caesar,Dwight D. Eisenhower,Genghis Khan,Joan of Arc,Hannibal,Sun Tzu,Douglas MacArthur,George S. Patton,Attila the Hun,Andrew Jackson,William Tecumseh Sherman,Stonewall Jackson,Erwin Rommel,Marquis de Lafayette,Benedict Arnold,Horatio Nelson,Spartacus,Sitting Bull,Crazy Horse,Geronimo,Saladin,Custer,Colin Powell,Simon Bolivar,Toussaint Louverture,Shaka Zulu,Scipio Africanus,Mark Antony,Chester Nimitz,Duke of Wellington,Leonidas,El Cid')
    # ---- places
    CC=json.load(open(DB+'/cities.json'));cn=collections.defaultdict(collections.Counter);us=collections.defaultdict(collections.Counter);allc=collections.Counter()
    for n,c,a,p in CC:cn[c][n]=max(cn[c][n],p);allc[n]+=p;(us[a]if c=='US'else{}).__setitem__(n,max(us[a][n]if c=='US'else 0,p))
    def rankc(d):
        low={clean(n)for n in d};r={}
        for n,p in d.items():
            m=re.match(r'(?:West|East|North|South|New South|Greater|Old) (.+)',n)
            if re.search(r'(?i)^(sector|brgy|barangay|district|zone|ward|kreis) |\d| terrace$|kerulet|kreis',n):continue
            r[n]=p*(.15 if m and clean(m[1])in low else 1)
        return r
    CT={'USKY':'Louisville,Lexington,Bowling Green,Frankfort,Owensboro,Covington','USLA':'New Orleans,Baton Rouge,Shreveport,Lafayette,Lake Charles,Monroe','USCA':'Los Angeles,San Francisco,San Diego,Sacramento,San Jose,Oakland,Long Beach,Fresno,Anaheim,Hollywood,Beverly Hills,Compton,Malibu','USNY':'New York City,Buffalo,Albany,Syracuse,Rochester,Brooklyn,Yonkers,Queens,Manhattan,Ithaca','USFL':'Miami,Orlando,Tampa,Jacksonville,Tallahassee,Fort Lauderdale,Key West,Daytona Beach,Naples,Pensacola','USTX':'Houston,Dallas,Austin,San Antonio,Fort Worth,El Paso,Waco,Plano,Arlington,Corpus Christi','USWA':'Seattle,Spokane,Tacoma,Olympia,Vancouver,Bellevue','USIL':'Chicago,Springfield,Peoria,Naperville,Rockford,Aurora,Champaign,Evanston','USMA':'Boston,Cambridge,Salem,Worcester,Springfield,Plymouth,Lowell','USNJ':'Newark,Jersey City,Trenton,Atlantic City,Hoboken,Camden,Princeton','USMD':'Baltimore,Annapolis,Bethesda,Ocean City,Rockville,Columbia','USME':'Portland,Augusta,Bangor,Bar Harbor,Lewiston,Kennebunkport','USHI':'Honolulu,Hilo,Pearl City,Waikiki,Lahaina,Kailua','GB':'London,Manchester,Liverpool,Edinburgh,Birmingham,Oxford,Cambridge,Glasgow,Cardiff,Belfast,Bristol,Leeds,York,Bath,Brighton,Newcastle,Nottingham,Sheffield,Dover','CA':'Toronto,Vancouver,Montreal,Ottawa,Calgary,Quebec City,Edmonton,Winnipeg,Halifax,Niagara Falls,Victoria','MX':'Mexico City,Cancun,Tijuana,Guadalajara,Acapulco,Puerto Vallarta,Cabo San Lucas,Monterrey,Oaxaca,Juarez,Puebla,Cozumel','FR':'Paris,Nice,Cannes,Lyon,Marseille,Bordeaux,Versailles,Toulouse,Strasbourg,Lille','IT':'Rome,Venice,Milan,Florence,Naples,Pisa,Verona,Turin,Bologna,Genoa,Palermo,Pompeii,Siena','DE':'Berlin,Munich,Frankfurt,Hamburg,Cologne,Dresden,Dusseldorf,Stuttgart,Bremen,Leipzig,Nuremberg','ES':'Madrid,Barcelona,Seville,Valencia,Ibiza,Granada,Bilbao,Malaga,Toledo,Pamplona','JP':'Tokyo,Kyoto,Osaka,Hiroshima,Nagasaki,Yokohama,Nagoya,Sapporo,Kobe,Nara,Fukuoka','CN':'Beijing,Shanghai,Hong Kong,Wuhan,Shenzhen,Guangzhou,Nanjing,Chengdu,Xian,Tianjin,Harbin','IN':'Mumbai,New Delhi,Delhi,Bangalore,Kolkata,Chennai,Hyderabad,Agra,Jaipur,Pune,Varanasi','AU':'Sydney,Melbourne,Perth,Brisbane,Adelaide,Canberra,Darwin,Cairns,Hobart,Gold Coast,Alice Springs','BR':'Rio de Janeiro,Sao Paulo,Brasilia,Salvador,Manaus,Recife,Fortaleza,Curitiba','RU':'Moscow,Saint Petersburg,Vladivostok,Sochi,Volgograd,Kazan,Novosibirsk','IE':'Dublin,Cork,Galway,Limerick,Waterford,Kilkenny','NL':'Amsterdam,Rotterdam,The Hague,Utrecht,Eindhoven,Delft,Maastricht','GR':'Athens,Sparta,Thessaloniki,Mykonos,Corinth,Olympia,Santorini,Delphi','TR':'Istanbul,Ankara,Izmir,Antalya,Bodrum,Bursa','EG':'Cairo,Alexandria,Giza,Luxor,Aswan,Sharm el Sheikh','ZA':'Johannesburg,Cape Town,Durban,Pretoria,Soweto,Port Elizabeth,Bloemfontein','PH':'Manila,Quezon City,Cebu City,Davao,Makati,Angeles City,Boracay','PL':'Warsaw,Krakow,Gdansk,Lodz,Poznan,Wroclaw,Lublin,Oswiecim','PT':'Lisbon,Porto,Sintra,Faro,Lagos,Coimbra,Fatima,Braga','CH':'Zurich,Geneva,Bern,Basel,Lucerne,Lausanne,Zermatt,Davos,Interlaken,St. Moritz','AT':'Vienna,Salzburg,Innsbruck,Graz,Linz,Hallstatt','BE':'Brussels,Bruges,Antwerp,Ghent,Ypres,Liege,Waterloo','SE':'Stockholm,Gothenburg,Malmo,Uppsala,Lund','DK':'Copenhagen,Aarhus,Odense,Aalborg,Billund','CZ':'Prague,Brno,Ostrava,Pilsen,Karlovy Vary','RO':'Bucharest,Cluj-Napoca,Timisoara,Brasov,Constanta,Sibiu','SA':'Mecca,Riyadh,Medina,Jeddah,Dammam,Taif','IQ':'Baghdad,Mosul,Basra,Fallujah,Erbil,Tikrit','IR':'Tehran,Isfahan,Shiraz,Qom,Tabriz,Mashhad','IL':'Jerusalem,Tel Aviv,Nazareth,Haifa,Eilat,Beersheba','UA':'Kyiv,Odessa,Kharkiv,Lviv,Mariupol,Chernobyl,Bakhmut','NG':'Lagos,Abuja,Kano,Ibadan,Port Harcourt,Benin City','AR':'Buenos Aires,Cordoba,Mendoza,Rosario,Ushuaia,Bariloche','CO':'Bogota,Medellin,Cartagena,Cali,Barranquilla,Santa Marta','PE':'Lima,Cusco,Arequipa,Iquitos,Trujillo,Nazca','CU':'Havana,Santiago de Cuba,Guantanamo,Varadero,Trinidad,Santa Clara','PR':'San Juan,Ponce,Bayamon,Carolina,Mayaguez,Caguas,Fajardo,Aguadilla','DO':'Santo Domingo,Punta Cana,Santiago,Puerto Plata,La Romana,San Cristobal','MA':'Casablanca,Marrakesh,Rabat,Fez,Tangier,Chefchaouen','VN':'Hanoi,Ho Chi Minh City,Hue,Da Nang,Hoi An,Nha Trang','TH':'Bangkok,Phuket,Chiang Mai,Pattaya,Krabi,Ayutthaya','ID':'Jakarta,Denpasar,Ubud,Bandung,Surabaya,Yogyakarta','KR':'Seoul,Busan,Incheon,Daegu,Pyeongchang,Daejeon','NZ':'Auckland,Wellington,Christchurch,Queenstown,Hamilton,Dunedin,Rotorua','NO':'Oslo,Bergen,Trondheim,Stavanger,Tromso,Lillehammer','FI':'Helsinki,Tampere,Turku,Espoo,Rovaniemi,Oulu','HU':'Budapest,Debrecen,Szeged,Pecs,Eger','VE':'Caracas,Maracaibo,Valencia,Barquisimeto,Merida','CL':'Santiago,Valparaiso,Vina del Mar,Punta Arenas,Antofagasta,Concepcion'}
    out['+city']=[[clean(n)]for n,_ in allc.most_common(60000)if fine(n)]
    for c,q in{'GB':'the United Kingdom','CA':'Canada','MX':'Mexico','FR':'France','IT':'Italy','DE':'Germany','ES':'Spain','JP':'Japan','CN':'China','IN':'India','AU':'Australia','BR':'Brazil','RU':'Russia','IE':'Ireland','NL':'the Netherlands','GR':'Greece','TR':'Turkey','EG':'Egypt','ZA':'South Africa','NG':'Nigeria','KR':'South Korea','PH':'the Philippines','ID':'Indonesia','TH':'Thailand','VN':'Vietnam','PK':'Pakistan','UA':'Ukraine','PL':'Poland','SE':'Sweden','NO':'Norway','CH':'Switzerland','AT':'Austria','BE':'Belgium','PT':'Portugal','AR':'Argentina','CO':'Colombia','CL':'Chile','PE':'Peru','CU':'Cuba','PR':'Puerto Rico','DO':'the Dominican Republic','MA':'Morocco','KE':'Kenya','IL':'Israel','SA':'Saudi Arabia','IR':'Iran','IQ':'Iraq','NZ':'New Zealand','FI':'Finland','DK':'Denmark','RO':'Romania','HU':'Hungary','CZ':'Czechia','GT':'Guatemala','SV':'El Salvador','VE':'Venezuela','HN':'Honduras','ET':'Ethiopia','GH':'Ghana','BD':'Bangladesh'}.items():
        put('in-'+c.lower(),'places',f'Name a city or town in {q}',rankc(cn[c]),CT.get(c,''),x='city',cap=12000,least=30)
    ST=dict(zip('AL AK AZ AR CA CO CT FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA SC SD TN TX UT VT VA WA WV WI WY'.split(),'Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming'.split(',')))
    for a,q in ST.items():put('us-'+a.lower(),'places',f'Name a city or town in {"the state of "if q in("Washington","New York","Georgia")else""}{q}',rankc(us[a]),CT.get('US'+a,''),x='city',alias=lambda n:['lexington']if n.startswith('Lexington')else['st '+n[6:]]if n.startswith('Saint ')else[],least=30)
    big=collections.Counter()
    for a in us:
        for n,p in us[a].items():big[n]=max(big[n],p)
    put('uscity','places','Name a city or town in the United States',big,x='city',letter=True,cap=16000)
    cont=collections.defaultdict(list)
    for r in rd('dr/csv/countries.csv'):
        k='South America'if r['subregion']=='South America'else'the Caribbean'if r['subregion']=='Caribbean'else'Oceania'if r['region']=='Oceania'else r['region']
        cont[k].append((r['name'],num(r['population'])))
    for k,tp in{'Europe':'France,Germany,Italy,Spain,England,United Kingdom,Greece,Poland,Sweden,Ireland,Switzerland,Ukraine,Netherlands,Norway,Portugal','Asia':'China,Japan,India,South Korea,Russia,Thailand,Vietnam,North Korea,Saudi Arabia,Iran,Iraq,Philippines,Indonesia,Pakistan,Israel','the Caribbean':'Jamaica,Cuba,Haiti,Dominican Republic,Bahamas,Puerto Rico,Barbados,Trinidad and Tobago','Oceania':'Australia,New Zealand,Fiji,Samoa,Tonga'}.items():put('cont-'+clean(k).replace(' ',''),'places',f'Name a country or territory in {k}',dict(cont[k]),tp,least=20,alias=lambda n:{'United Kingdom':['uk','britain','great britain'],'Vatican City State (Holy See)':['vatican city','vatican'],'Czech Republic':['czechia']}.get(n,[])+title(n))
    ap={};rt=collections.Counter()
    for r in csv.reader(open(G+'air/data/routes.dat',encoding='utf8')):rt[r[2]]+=1;rt[r[4]]+=1
    for r in csv.reader(open(G+'air/data/airports.dat',encoding='utf8')):
        if r[4]!='\\N'and rt[r[4]]>0:ap[r[1]]=(rt[r[4]]*(2.5 if r[3]=='United States'else 1),r[4],r[2])
    cu=set()
    def apa(n):
        v=ap.get(n);a=[re.sub(r'(?i) (international|regional|municipal|intercontinental)?\s*(airport|airfield)$','',n)]
        if v:
            a.append(v[1])
            if v[2]not in cu:cu.add(v[2]);a.append(v[2])
        return a
    put('airport','places','Name an airport',{k:v[0]for k,v in ap.items()},alias=apa,x='airport,international airport',clever='jfk,lax')
    act={}
    for r in csv.reader(open(G+'air/data/airlines.dat',encoding='utf8')):
        if r[7]=='Y'and r[1]:act[r[1]]=r[3]
    arc=collections.Counter(r[0]for r in csv.reader(open(G+'air/data/routes.dat',encoding='utf8')))
    put('airline','things','Name an airline',{k:arc.get(v,0)for k,v in act.items()},'Delta Air Lines,American Airlines,United Airlines,Southwest Airlines,Spirit Airlines,JetBlue Airways,Frontier Airlines,Alaska Airlines,Emirates,British Airways,Air France,Hawaiian Airlines,Lufthansa,Qatar Airways,Virgin Atlantic,Ryanair,Allegiant Air,Air Canada,KLM,Korean Air,Japan Airlines,Singapore Airlines,Qantas,Turkish Airlines,Etihad Airways,easyJet',alias=lambda n:[re.sub(r'(?i) (air ?lines?|airways|air|aviation)$','',n)],cap=900,clever='pan am,twa')
    ca={r['name']:-num(r['fame_rank'],9e9)for r in T('2026-09-01','world_castles.csv')}
    put('castle','places','Name a castle, fort or palace',ca,'Windsor Castle,Buckingham Palace,Hogwarts,Cinderella Castle,Neuschwanstein Castle,Palace of Versailles,Tower of London,Edinburgh Castle,Alhambra,Great Wall of China,The Alamo,Bran Castle,Fort Knox,Balmoral Castle,Forbidden City,Himeji Castle,Mont-Saint-Michel,Red Fort,Topkapi Palace,Prague Castle,Fort Sumter,White Castle'.replace(',White Castle',''),alias=lambda n:[re.sub(r'(?i)( castle| palace| fort| fortress)$|^(castle of |chateau de |château de |palace of |fort |schloss |burg |castillo de |castello di )','',n)]+title(n))
    vo={r['volcano_name']:Z(clean(r['volcano_name']),'en')for r in T('2020-05-12','volcano.csv')}
    put('volcano','places','Name a volcano',{k:v if v<4.2 else 1 for k,v in vo.items()},'Mount Vesuvius,Mount St. Helens,Kilauea,Mauna Loa,Mount Fuji,Krakatoa,Yellowstone,Mount Etna,Mauna Kea,Eyjafjallajokull,Mount Rainier,Popocatepetl,Mount Pinatubo,Mount Kilimanjaro,Cotopaxi,Mount Hood,Olympus Mons,Stromboli,Tambora,Santorini,Mount Doom',x='mount,mt,volcano',alias=lambda n:[re.sub('^(Mount|Mt\\.?) ','',n)])
    np=collections.Counter()
    for r in T('2019-09-17','national_parks.csv'):
        if r['unit_type']=='National Park'and r['year']=='2016':np[r['parkname']if r['parkname']not in('','NA')else re.sub(' National Park.*','',r['unit_name'])]+=num(r['visitors'])
    put('natpark','places','Name a US national park',np,'Yellowstone,Yosemite,Grand Canyon,Zion,Great Smoky Mountains,Glacier,Rocky Mountain,Everglades,Arches,Acadia,Joshua Tree,Death Valley,Grand Teton,Sequoia,Bryce Canyon,Redwood,Denali,Badlands,Olympic,Mount Rainier,Shenandoah,Big Bend,Carlsbad Caverns,Mammoth Cave,White Sands,New River Gorge,Gateway Arch,Indiana Dunes,Cuyahoga Valley,Hot Springs,Crater Lake,Saguaro,Petrified Forest,Mesa Verde,Canyonlands,Capitol Reef,Lassen Volcanic,Kings Canyon,Haleakala,Hawaii Volcanoes,Biscayne,Dry Tortugas,Congaree,Virgin Islands,Isle Royale,Voyageurs,Theodore Roosevelt,Wind Cave,Great Basin,Great Sand Dunes,Black Canyon of the Gunnison,Guadalupe Mountains,Channel Islands,Pinnacles,North Cascades,Glacier Bay,Kenai Fjords,Katmai,Lake Clark,Wrangell-St. Elias,Kobuk Valley,Gates of the Arctic,American Samoa',x='national park,park',alias=lambda n:['smoky mountains']if'Smoky'in n else[])
    un=json.load(open(G+'uni/world_universities_and_domains.json'));uu=[x['name']for x in un if x['country']=='United States']
    tp='Harvard University,Yale University,Stanford University,Princeton University,Massachusetts Institute of Technology,University of Michigan,Ohio State University,University of Alabama,Duke University,University of Texas at Austin,University of California Los Angeles,New York University,Columbia University,University of Florida,Penn State University,University of Georgia,Louisiana State University,University of Southern California,Florida State University,Texas A&M University,University of North Carolina at Chapel Hill,University of Notre Dame,Michigan State University,Brown University,Cornell University,Dartmouth College,University of Pennsylvania,Howard University,Auburn University,Clemson University,University of Tennessee,University of Wisconsin,University of Oregon,University of Miami,Boston University,Northwestern University,Vanderbilt University,University of Kentucky,University of Kansas,Syracuse University,Georgetown University,Arizona State University,Spelman College,Morehouse College,Julliard'.replace('Julliard','The Juilliard School')
    short={'Massachusetts Institute of Technology':['mit'],'University of California Los Angeles':['ucla'],'New York University':['nyu'],'Louisiana State University':['lsu'],'University of Southern California':['usc'],'Florida State University':['fsu'],'University of North Carolina at Chapel Hill':['unc','north carolina'],'University of Pennsylvania':['upenn','penn'],'Arizona State University':['asu'],'University of Texas at Austin':['texas','ut austin','university of texas'],'Ohio State University':['osu'],'Michigan State University':['msu'],'Boston University':['bu'],'University of Miami':['the u']}
    def ua(n):
        a=short.get(n,[])+[re.sub(r'(?i)^the ','',n),re.sub(r'(?i)^(the )?university of | (university|college)$','',n)];return[x for x in a if x.lower()not in('state',)]
    put('college','places','Name a US college or university',uu,tp,alias=ua,letter=True);cv={'GB':0,'CA':0}
    put('worlduni','places','Name a university outside the United States',[x['name']for x in un if x['country']!='United States'],'University of Oxford,University of Cambridge,University of Toronto,McGill University,University of Edinburgh,University of St. Andrews,University of British Columbia,Imperial College London,University College London,London School of Economics and Political Science,University of Tokyo,Peking University,Tsinghua University,University of Melbourne,University of Sydney,Trinity College Dublin,University of Waterloo,National University of Singapore,University of Manchester,Seoul National University,ETH Zurich,University of Cape Town,University of Bologna,Queen\'s University,Kyoto University',alias=ua,cap=9000)
    # ---- companies
    co=[r['Security']for r in rd('sp/data/constituents.csv')]
    f5=json.load(open(DB+'/corp/data/corporations/fortune500.json'));f5=next(v for v in f5.values()if isinstance(v,list))
    sfx=lambda n:[re.sub(r"(?i),? \(.*\)|,? (inc\.?|corp\.?|corporation|company|co\.?|group|holdings?|plc|ltd\.?|technologies|international|stores|brands|platforms|industries|enterprises|motor|com|& co\.?)$",'',n)]
    put('company','things','Name a company',co+f5,'Apple,Google,Amazon,Microsoft,Walmart,Nike,Disney,Tesla,McDonald\'s,Target,Coca-Cola,Pepsi,Starbucks,Facebook,Meta,Netflix,Samsung,Sony,Nintendo,Ford,Toyota,Costco,Uber,Spotify,OpenAI,Nvidia,Intel,Dell,IBM,Adidas,FedEx,UPS,Verizon,AT&T,T-Mobile,Visa,Mastercard,Nestle,Kellogg\'s,Honda,General Motors,Boeing,SpaceX,Anthropic,Roblox,TikTok,Snapchat,Home Depot,Lowe\'s,Best Buy,Chipotle,Johnson & Johnson,Procter & Gamble,LEGO,Mattel,Hasbro,Crayola',alias=lambda n:sfx(n)+sfx(sfx(n)[0]),letter=True,clever='blackrock,raytheon')
    return out

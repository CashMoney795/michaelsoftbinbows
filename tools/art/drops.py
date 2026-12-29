from bits import *
from skies import *
# Full scenes behind each game. The middle stays calm so the game reads.
def floor(m,z=0):return cube((0,20,z-.5),(90,90,1),m,b=0)
def d_reel():
 world('#0a6ad0','#38c8f0','#a8f4ff',1.0,low='#0a3a7a',horizon=.42);cam((0,-15,3.4),(0,10,4.0),26);sun((.4,0,.4),2.2,'#d8fff8',.1);area((0,-8,14),(0,6,0),10,1500,'#c8fbff')
 land(lambda x,y:.25*math.sin(x*.4)*math.cos(y*.3),-40,40,-12,50,120,noisecol(mat('rs','#f4dca8',.85),'#d8b070','#fff4d0',1.2,6,bump=.2));cs=['#ff5a7a','#ff9a3c','#c06bff','#ffd23f'];random.seed(3);g=mat('dome','#c8f6ff',.0,trans=1,ior=1.03,coat=1)
 for s in(-1,1):
  for i in range(9):x=s*random.uniform(6.2,13);y=random.uniform(-3,10);coral((x,y,0),random.uniform(1.2,2.6),cs[i%4],i,10)
  for i in range(9):x=s*random.uniform(6.5,13);y=random.uniform(0,8);tube([(x,y,0),(x+.2,y,1.6),(x-.2,y,3.2),(x+.2,y,5)],.1,mat('kelp','#4ac83a',.3,coat=.6,sss=.2),radii=[1,1.2,1,.3])
  cube((s*7.6,-4,1.0),(1.9,1.9,1.9),P('#ffffff' if s<0 else '#ff4a5a',.12),(.0,.12*s,.4*s),b=.26)
  for a,b_ in((-.5,-.5),(.5,.5),(0,0),(.5,-.5),(-.5,.5)):q=Vector((a,-.96,b_));q.rotate(__import__('mathutils').Euler((0,.12*s,.4*s)));sph((s*7.6+q.x,-4+q.y,1.0+q.z),.17,P('#0670b8') if s<0 else W(),seg=18)
 for i in range(5):tor((0,4+i*6.5,3.5),11.5,.32,mat('rib','#e8f6fc',.12,coat=1,metal=.3),(math.pi/2,0,0))
 for i in range(30):fishlet((random.uniform(-16,16),random.uniform(12,30),random.uniform(3,14)),random.uniform(1.2,2.4),cs[i%4],random.choice([-1,1]))
 for i in range(40):bubble((random.uniform(-13,13),random.uniform(-4,14),random.uniform(1,12)),random.uniform(.08,.4))
def d_spell():
 world('#ffffff','#ffffff','#ffe8f6',1.0,low='#ffd0ee');cam((0,-15,4),(0,10,4),28);area((-8,-8,12),(0,4,3),8,900,'#ffffff');k=mat('mk','#0a0a12',.12,coat=1);floor(mat('wf','#ffffff',.08,coat=1));cs=['#ff2fa0','#8ae010','#28c8ff','#ffb000','#a05aff']
 for s in(-1,1):
  for j in range(7):tube([(s*(5.4+(.5+a*.42)*math.cos(a*.5+j*.9)+j*.6),4+j*.35,3.6+(.4+a*.36)*math.sin(a*.5+j*.9)) for a in range(16)],.26,P(cs[j%5]) if j%3 else k,radii=[.15+.95*i/15 for i in range(16)])
  for i in range(5):o=text('',1);cube((s*(7.2+i*.4),1.2,1.2+i*2.1),(2.6-.3*i,1.8,2.0),k,(0,0,-s*.3),b=.14);cyl((s*(7.0+i*.4),.24,1.2+i*2.1),.72-.09*i,.16,mat('spg','#3a3a4c',.25,metal=.6),(math.pi/2,0,-s*.3));tor((s*(7.0+i*.4),.16,1.2+i*2.1),.72-.09*i,.07,mat('n'+cs[i],cs[i],emit=2.5),(math.pi/2,0,-s*.3))
 random.seed(5)
 for i in range(16):
  x=random.uniform(-14,14);z=random.uniform(6.5,12) if abs(x)<6 else random.uniform(3,12);c=cs[i%5]
  for q in range(10):a=random.uniform(0,6.28);r=random.random()*1.2;sph((x+math.cos(a)*r,10,z+math.sin(a)*r),random.uniform(.12,.6)*(1.3-r*.7),P(c),(1,.12,1),seg=20)
 for i,c in enumerate('AEQZKR?&'):x=(-1)**i*(3.8+i*1.0);text(c,1.6,[k,P(cs[i%5])][i%2],(x,5+i*.4,9-.35*i),(math.pi/2,random.uniform(-.3,.3),0),depth=.25,b=.06,font=FB)
def d_park():
 world('#9cc0d8','#eaf2f6','#ffffff',1.0,low='#dfe3e6');sun((.85,.05,-1.0),4.2,'#fff0dc',.015);cam((0,-16,3.6),(0,20,5.4),24);w=mat('cw','#f4f5f6',.4,coat=.3);o=OR();g=mat('cg','#8a949c',.35,metal=.3);floor(mat('fl','#e4e8ea',.22,coat=.7));random.seed(3)
 for s in(-1,1):
  for i in range(13):
   y=-6+i*4.4;h=random.uniform(5,17);ww=random.uniform(3,4.6);x=s*(8.0+random.uniform(0,2.6));cube((x,y,h/2),(ww,3.6,h),w,b=.08);f=x-s*ww/2
   if i%3==0:cube((f-s*.03,y,h*.5),(.08,.5,h*.9),o,b=0)
   for q in range(int(h/.8)):
    if i%3:cube((f-s*.02,y,.7+q*.8),(.05,2.7,.26),g if i%2 else mat('glz','#8ac0dc',.05,metal=.6,coat=1),b=0)
   if i%4==1:cube((x,y,h+.1),(ww+.3,3.9,.24),o,b=.03)
  for i in range(3):tube([(s*(5.2),2+i*9,8.6+i),(s*5.2,40,8.6+i)],.22,o if i==1 else w)
 for i in range(6):q=shape([(-1.0,0),(.0,1.2),(1.0,0),(.42,0),(.42,-1.4),(-.42,-1.4),(-.42,0)],.02,o,(0,-6+i*6,.02),(0,0,0),b=0);q.scale=(1,1.4,1)
 for i in range(4):cube((0,14+i*9,11+i*.4),(17,.8,.7),w,b=.05);cube((0,13.55+i*9,11+i*.4),(17,.06,.18),o,b=0)
 tor((0,46,8),7,.6,o,(math.pi/2,0,0));sph((0,48,8),4.2,W())
 for s,t in((-1,'?'),(1,'42')):text(t,3.4,o,(s*6.9,0,1.7),(math.pi/2,0,-s*.35),depth=.4,b=.08,font=FB)
def d_plink():
 world('#1a88ec','#a8e4ff','#fff8d8',1.05);sun((.7,0,-.6),4,'#fff2c0',.03);cam((0,-14,3.2),(0,20,5.4),26);fn=lambda x,y:hillf(x,y)-.6;land(fn,-46,46,-14,70,150,gm('#4aa810','#c8f850',.5));grass(blades(fn,80000,-26,26,-13.5,24),gm('#4aa810','#c8f850',.9),.32,.02,.4);y=P('#ffc21c',.1);r=P('#ff9a10',.12)
 for x,yy,z,s in((-9,6,8.5,2.2),(10,9,10.2,2.8),(-12,14,3.4,1.7),(8.6,1,2.6,1.4)):
  for i in range(16):a=i/16*6.283;shape([(-.16*s,1.0*s),(.16*s,1.0*s),(0,1.45*s)],.2,r,(x,yy,z),(math.pi/2,a,0),b=.04)
  sph((x,yy,z),1.05*s,y,(1,.5,1));face((x,yy-.52*s,z),1.35*s,'yay' if s>2 else '',gap=.32)
 random.seed(2)
 for i in range(34):x=random.choice([-1,1])*random.uniform(4.6,14);sph((x,random.uniform(-2,12),random.uniform(1.5,12)),random.uniform(.25,.62),P(['#1e9cf0','#ffb200','#6cc628','#ff5a8a','#ffffff'][i%5],.06),seg=28)
 for i,(x,yy,z,s) in enumerate(((-20,55,17,3.4),(6,60,22,4),(26,56,14,3.2))):cloud((x,yy,z),s,i)
 for i,(x,yy) in enumerate(((-10,11),(12,14),(17,18),(-16,18))):tree((x,yy,fn(x,yy)-.1),1.5,seed=i)
def d_deep():
 world('#0a5ab0','#0a2a78','#041040',.8,low='#01041a',horizon=.4);cam((0,-14,4),(0,12,4.4),26);area((0,4,26),(0,8,0),10,3800,'#6ad8ff');n=noisecol(mat('nv','#10184a',.8),'#060a28','#1f2c6c',1,6,bump=.4);land(lambda x,y:.7*math.sin(x*.5)*math.cos(y*.4)-1.0,-40,40,-12,50,130,n);random.seed(8)
 for i in range(18):x=random.choice([-1,1])*random.uniform(5.6,16);lathe([(1.2,0),(.9,1.2),(.6,2.6),(.0,random.uniform(3,7))],n,p=(x,random.uniform(0,16),-1.2))
 gs=[mat('g'+c,c,.2,emit=6) for c in('#38f0ff','#ff5ad8','#8aff6a','#ffe060')]
 for i in range(130):x=random.uniform(-15,15);sph((x,random.uniform(-3,18),random.uniform(-.6,12)),random.uniform(.025,.09),gs[i%4],seg=8)
 for x,y,z,s,c in((-8.2,3,7.6,1.5,0),(9.4,5,9.0,1.8,1),(-11.5,9,4.2,1.1,1),(12.5,10,4.0,1.2,0),(7.0,1,3.0,.8,2)):
  j=mat('jf'+str(c),['#38d8ff','#ff7ae0','#8affa0'][c],.1,trans=.5,ior=1.1,coat=1,emit=1.1);lathe([(1.0*s,0),(1.05*s,.2*s),(.8*s,.75*s),(0,1.0*s)],j,p=(x,y,z))
  for i in range(8):a=i/8*6.28;tube([(x+math.cos(a)*.7*s,y+math.sin(a)*.7*s,z),(x+math.cos(a)*.8*s+.2,y,z-1.2*s),(x+math.cos(a)*.5*s-.2,y,z-2.3*s),(x+math.cos(a)*.6*s,y,z-3.2*s)],.05*s,j,radii=[1,1,.7,.1])
 w=mat('whl','#1a2a6a',.4,coat=.4);sph((3,34,9),4.2,w,(2.3,.9,.85));shape([(0,0),(3.4,2.6),(2.6,0),(3.4,-1.6)],.4,w,(11.6,34,9.6),b=.2,bez=True)
 for i in range(50):bubble((random.uniform(-12,12),random.uniform(-4,12),random.uniform(0,12)),random.uniform(.04,.22))
def d_blob():
 world('#a86af8','#ffb8e8','#fff0fc',1.0,low='#ff9ad8');sun((.7,0,-.5),2.6,'#ffffff',.06);area((-6,-8,12),(0,4,2),8,900);cam((0,-14,3.6),(0,12,4.4),26);floor(mat('pf','#ff8ad0',.06,coat=1,sss=.3));hs=['#f0304a','#1e9cf0','#6cc81a','#ffc018','#a06bff'];random.seed(6);t=mat('tubeg','#ffffff',.0,trans=1,ior=1.03,coat=1)
 def bl(p,r,c,k=''):sph(p,r,mat('bl'+c,c,.07,coat=1,sss=.35),(1,1,.94));face((p[0],p[1]-r*.94,p[2]+r*.12),r*1.5,k,gap=.24,er=.13,mw=.24)
 for s in(-1,1):
  for i,(x,y,R) in enumerate(((7.4,2,1.25),(11.4,6,1.7),(6.6,9,1.0))):
   lathe([(R,0),(R,14)],t,p=(s*x,y,0),sub=False);tor((s*x,y,.2),R+.15,.28,W());tor((s*x,y,5.5+i),R+.05,.14,P('#ff4aa8'))
   for q in range(int(9/R*1.6)):a=q*2.3;bl((s*x+math.cos(a)*R*.42,y+math.sin(a)*R*.3,.9+q*R*.62),R*.5,hs[(q+i)%5],'yay' if q%4==0 else '')
  bl((s*5.4,-3.5,.95),1.0,hs[0 if s<0 else 1],'yay');bl((s*8.0,-3,.75),.8,hs[3 if s<0 else 2]);bl((s*4.2,-1.5,.5),.55,hs[2 if s<0 else 4])
 for i in range(7):tor((0,20+i*3,5),9-.4*i,.35,P(['#ffffff','#ff7ac8'][i%2],.1),(math.pi/2,0,0))
 for i in range(24):bubble((random.uniform(-11,11),random.uniform(-4,12),random.uniform(3,12)),random.uniform(.12,.6),'#fff0fc')
def d_bluff():
 world('#1a0428','#4a0a4a','#8a1a5a',.5,low='#14021e');cam((0,-15,4),(0,10,4.6),27);area((-6,-8,12),(0,3,2),5,1500,'#ffe0f0');area((7,-6,10),(0,3,2),5,900,'#ff9ae0');v=mat('vel','#a00f48',.55,sss=.1);floor(mat('stg','#2a0a34',.07,coat=1));bu=mat('bulb','#fff0b0',emit=7,emitcol='#ffd050');go=GO()
 for i in range(46):x=-15+i*.67;lathe([(.42,0),(.3,6),(.4,14)],v,p=(x,8.5+.35*(i%2),0))
 for s in(-1,1):
  for i in range(9):tube([(s*(5.6+i*.62),6.5,13),(s*(5.8+i*.72),6.2,7.5),(s*(8.6+i*.35),6.0,5.2),(s*(8.4+i*.42),6.0,0)],.5,v)
  tor((s*8.9,5.6,5.2),1.7,.16,go,(0,.2,0),(1,.5,1))
  for q in range(4):
   for j in range(4+q*2):cyl((s*(6.8+q*1.3),-2.5+q*.8,.12+j*.24),.62,.21,P(['#e8203c','#1e9cf0','#ffb000','#a06bff'][q]) if j%2==0 else W(),b=.05)
 for i in range(13):lathe([(.1,-1.6+.05*abs(i-6)),(.62,-.4),(.66,1.4)],v,p=(-10.4+i*1.74,5.6,12.2))
 for i in range(34):sph((-13+i*.79,4.9,10.6-.0*i),.16,bu,seg=14)
 for i in range(24):sph((-11.5+i,1.2,.12),.13,bu,seg=12)
def d_chess():
 world('#a8ccc8','#eaf6f0','#ffffff',1.0,low='#c8d8b0');sun((.8,.1,-.9),4.0,'#fff0d0',.04);cam((0,-15,3.4),(0,14,3.6),26);wd=noisecol(mat('wd','#e0b880',.35,coat=.5),'#c89858','#f0d4a0',.7,8);floor(wd);m=gm('#3f8a14','#a4d844',1.2);random.seed(3)
 for i in range(-9,10):cube((i*1.8,-4,.01),(.03,22,.02),mat('ln','#8a5a2c',.8),b=0)
 cube((0,13,.12),(60,12,.2),mat('raked','#f4f0e6',.9),b=0)
 for i in range(9):tor((-2.5,14,.2),2.2+.5*i,.06,mat('raked2','#ddd4be',.9))
 st=noisecol(mat('st2','#9aa4a0',.8),'#7a8482','#c0c8c0',1.4,8,bump=.3);sph((-2.5,14,.6),1.7,st,(1.2,1,1.0));sph((-1.0,13,.3),.8,st)
 for x,y,r in((-12,20,4),(-6,24,4.6),(5,24,5),(12,20,4.2),(17,24,5)):sph((x,y,0),r,m,(1.3,1,.5))
 mr=noisecol(mat('maple','#f0502a',.5,sss=.3),'#e8301a','#ff9a3a',2,3)
 for cx,s in((9.5,1),(-14,.9)):
  tube([(cx,15,0),(cx-.5,15,3),(cx+.7,15,5),(cx,15,7.5)],.4,mat('bark','#8a5a34',.8),radii=[1.5,1.1,.8,.4])
  for i in range(420):a=random.gauss(0,2.5);sph((cx+a,15+random.gauss(0,1.3),7.4-.12*a*a+random.gauss(0,.8)),random.uniform(.18,.42),mr,seg=8)
 dw=mat('dwood','#6a3a1c',.4,coat=.4);pp=mat('paper','#fffaf0',.9,emit=.25)
 for s in(-1,1):
  cube((s*8.6,4,5),(.4,.4,11),dw,b=.04)
  for i in range(3):
   cube((s*(8.6+1.5+i*2.4),4,4.6),(2.3,.06,9),pp,b=0)
   for z in range(5):cube((s*(10.1+i*2.4),3.95,1.0+z*2.0),(2.3,.1,.1),dw,b=0)
   for q in(-1,0,1):cube((s*(10.1+i*2.4)+q*1.1,3.95,4.6),(.1,.1,9),dw,b=0)
 cube((0,4,9.6),(40,.5,.6),dw,b=.04)
 for x in(-5.4,5.4):lathe([(.35,0),(.95,.35),(1.1,1.2),(.95,2.05),(.35,2.4)],mat('ln','#fff0d0',.7,emit=1.6,emitcol='#ffd890'),p=(x,3,6.4));tube([(x,3,8.8),(x,3,9.4)],.05,dw)
 for s,f,c in((-1,king,mat('ivory','#fbf8f0',.12,coat=1,sss=.2)),(1,knight,mat('jade','#0a5a4a',.1,coat=1))):f((s*7.2,-3.2,0),1.7,c)
 for i in range(26):sph((random.uniform(-9,9),random.uniform(-7,2),.05),.13,mr,(1,1,.2),seg=8)
DR={k[2:]:v for k,v in list(globals().items()) if k.startswith('d_')}
if __name__=='__main__':
 a=sys.argv[1:];sc=float(a.pop(0)) if a and a[0][0].isdigit() else 1;os.makedirs('raw/d',exist_ok=True);os.makedirs('out/d',exist_ok=True)
 for k in(a or list(DR)):
  try:reset();DR[k]();render('d/'+k,int(1280*sc),int(720*sc),int(24+14*sc),clear=False,q=80)
  except Exception as e:
   import traceback;print('FAIL',k,e);traceback.print_exc()

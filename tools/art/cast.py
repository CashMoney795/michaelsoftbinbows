from wear import *
INK='#0b1c2c'
def ink():return mat('ink',INK,.25,coat=1)
def arc(x,z,w,h,y,m,r=.05,up=1,n=7):return tube([(x+(i/(n-1)-.5)*w,y,z+up*h*math.sin(i/(n-1)*math.pi)) for i in range(n)],r,m)
def face(c,s,mood='',m=None,gap=.42,er=.2,white=True,mouth=True,iris=None,lid=0,brow=None,lash=None,mw=.55):
 """c = middle of the face on the front surface, s = size"""
 x,y,z=c;m=m or ink();w=mat('eyew','#ffffff',.08,coat=1)
 for d in(-1,1):
  X_=x+d*gap*s
  if mood=='yay':arc(X_,z,er*2.1*s,er*1.3*s,y,m,.065*s)
  else:
   if white:sph((X_,y,z),er*1.25*s,w,(1,.35,1.25))
   sph((X_-d*.03*s,y-(.3*er*s if white else 0),z-.02*s),er*(.72 if white else .9)*s,mat('ir'+iris,iris,.1,coat=1) if iris else m,(1,.4,1.1))
   if iris:sph((X_-d*.03*s,y-.48*er*s,z-.02*s),er*.42*s,m,(1,.4,1.1))
   sph((X_-d*.03*s-.05*s,y-.62*er*s,z+.07*s),er*.24*s,mat('gli','#ffffff',.1,emit=1),seg=12)
   if lid:
    L=mat('lid'+str(lid),lid,.2,coat=1);sph((X_,y-.02,z+er*(.62 if mood!='sad' else .45)*s),er*1.42*s,L,(1,.42,.72))
  if lash:
   for k in range(3):tube([(X_+d*(er*.9+k*.02)*s,y-.05,z+er*(.7+k*.35)*s),(X_+d*(er*1.9-k*.12)*s,y-.08,z+er*(1.0+k*.5)*s)],.03*s,m)
  if mood=='sad' or brow:
   t=(.12 if mood=='sad' else brow)*s;tube([(X_-.2*s,y-.03,z+er*1.9*s-(-d*t)),(X_+.2*s,y-.03,z+er*1.9*s+(-d*t))],.05*s,m)
 if not mouth:return
 zz=z-.48*s
 if mood=='yay':
  shape([(-.3*s,0)]+[(math.cos(a)*.3*s,-abs(math.sin(a))*.36*s) for a in[math.pi+i*math.pi/10 for i in range(11)]],.04,ink(),(x,y-.02,zz+.1*s),b=.02);sph((x,y-.06,zz-.13*s),.13*s,mat('tng','#ff5a7a',.3,coat=1),(1.2,.3,.6))
 elif mood=='sad':arc(x,zz-.08*s,mw*s,.14*s,y,m,.055*s,1)
 else:arc(x,zz+.04*s,mw*s,.15*s,y,m,.055*s,-1)
def arms(m,z=2.0,x=1.1,r=.22,mood='',hand=None,spread=1.0,y=-.15):
 for s in(-1,1):
  p=[(s*x*.6,0,z),(s*x*1.05,y,z+.05)]+({'yay':[(s*(x+.55*spread),y,z+.55),(s*(x+.8*spread),y,z+1.25)],'sad':[(s*(x+.2),y,z-.5),(s*(x+.18),y,z-1.05)]}.get(mood,[(s*(x+.5*spread),y,z-.25),(s*(x+.75*spread),y,z-.8)]));tube(p,r,m);sph(p[-1],r*1.25,hand or m)
CAST={}
def cast(f):CAST[f.__name__]=f;return f
@cast
def dewey(k):
 bpy.context.scene.cycles.film_transparent_glass=True
 g=mat('dw','#b8f0ff',.02,trans=1,ior=1.13,coat=1);lathe([(0,.35),(.9,.4),(1.65,1.0),(1.85,1.9),(1.55,2.9),(.95,3.75),(.4,4.45),(.02,5.0)],g)
 c=mat('dc','#1ea0f0',.15,emit=.75,emitcol='#28b0ff',coat=1);ramp(c,[(0,'#0a5ad0'),(.5,'#28b0f8'),(1,'#b8f4ff')],lo=.4,hi=4);lathe([(0,.5),(.8,.55),(1.5,1.05),(1.68,1.9),(1.42,2.75),(.9,3.4),(0,3.75)],c)
 for x,z,r in((-.9,2.9,.13),(.8,3.0,.09),(1.1,2.5,.07),(-1.2,1.2,.1)):sph((x,-1.2,z),r,mat('db','#ffffff',.05,alpha=.6),seg=16)
 face((0,-1.74,2.05),1.25,k,gap=.4)
 for s in(-1,1):sph((s*.85,-1.62,1.55),.2,mat('blu','#ff8ac0',.4,alpha=.75),(1.2,.2,.7));sph((s*.6,-.4,.22),.36,c,(1,1.3,.6))
 arms(c,1.5,1.55,.17,k,spread=.7);m=P('#6ad01c');sph((.45,0,5.1),.5,m,(1,.4,.34),rot=(0,-.45,0));tube([(0,0,4.9),(.1,0,5.05),(.5,0,5.2)],.05,P('#3f9a14'))
@cast
def kevin(k):
 sh=mat('sh','#e8ecf0',.6);lathe([(0,0),(1.05,.02),(1.2,.4),(1.12,1.2),(.9,1.95),(.4,2.25),(0,2.3)],sh);arms(sh,1.75,.95,.23,k,hand=mat('kh','#8fa6b8',.2,coat=1))
 tie=P('#2a78d8');shape([(-.12,0),(.12,0),(.09,-.16),(.24,-1.15),(0,-1.42),(-.24,-1.15),(-.09,-.16)],.06,tie,(0,-1.08,2.12),(math.pi/2-.12,0,0));cube((-.55,-1.08,1.35),(.38,.05,.44),W(),b=.04);cube((-.55,-1.12,1.45),(.26,.03,.12),P('#2a78d8'),b=0)
 cyl((0,0,2.4),.24,.4,mat('kn','#8fa6b8',.2,coat=1));N=12
 for i in range(N):
  a=-i/N*2*math.pi+math.pi/2;t=1-i/N;r=.2+.15*t;c=mat(f'sp{i}','#%02x%02x%02x'%(int(200-170*t),int(214-80*t),int(226+20*t)),.08,coat=1,emit=.25*t);sph((math.cos(a)*1.2,0,4.05+math.sin(a)*1.2),r,c)
 sph((0,.05,4.05),.86,mat('kf','#f4f8fb',.12,coat=1),(1,.5,1));face((0,-.42,4.1),1.0,k,gap=.33,er=.17,lid='#c8d6e0' if k!='yay' else 0)
@cast
def gale(k):
 w=W();lathe([(0,0),(1.7,.02),(1.75,.12),(1.2,.75),(.55,1.05)],mat('hill','#62c81e',.5,sss=.2));random.seed(1)
 for i in range(70):a=random.uniform(0,6.28);r=random.uniform(.5,1.6);z=.95-.52*max(0,r-.55);tube([(math.cos(a)*r,math.sin(a)*r,z-.1),(math.cos(a)*r+.03,math.sin(a)*r,z+random.uniform(.1,.24))],.025,P(random.choice(['#3f9a14','#8ae030'])),radii=[1,.2])
 lathe([(.5,.8),(.34,2.2),(.26,3.6)],w);arms(w,2.2,.32,.13,k,spread=1.2,hand=P('#ff7ab8'))
 c=(0,-.35,4.05);rot={'yay':.5,'sad':1.0}.get(k,0)
 for i in range(3):
  a=rot+i*2*math.pi/3+math.pi/2;o=shape([(0,-.12),(.5,-.3),(1.4,-.24),(2.05,-.04),(2.1,.05),(1.2,.14),(0,.14)],.07,w,(0,.0,4.05),(math.pi/2,-a,0),b=.05,bez=True);sph((math.cos(a)*1.9,-.02,4.05+math.sin(a)*1.9),.12,P('#ff7ab8'))
 sph(c,.95,w,(1,.7,1));tor((0,.1,4.05),.95,.1,P('#ff7ab8'),(math.pi/2,0,0));face((0,-1.0,4.12),1.0,k,iris='#1a9a5a',gap=.36);
 for s in(-1,1):sph((s*.6,-.88,3.82),.16,P('#ffa8c8'),(1.2,.3,.7))
@cast
def wattson(k):
 cs=mat('lab','#f2f6f8',.55);lathe([(0,0),(1.25,.02),(1.35,.4),(1.12,1.3),(.85,2.0),(.45,2.2),(0,2.25)],cs);arms(cs,1.8,.9,.24,k,hand=P('#ffb038'));tube([(0,-1.3,.2),(0,-1.17,1.3),(0,-.8,2.1)],.03,P('#a8b8c4'));cube((.62,-1.15,1.1),(.5,.08,.42),cs,(.15,0,.4),b=.03)
 for i,c in enumerate(['#ff4a3c','#1e9cf0']):cyl((.55+i*.15,-1.2,1.38),.045,.35,P(c),(.15,0,0))
 shape([(-.42,.2),(-.42,-.2),(0,0),(.42,-.2),(.42,.2),(0,0)],.08,P('#6ad01c'),(0,-.88,2.12),b=.03)
 for i in range(4):tor((0,0,2.3+i*.15),.5-.0*i,.09,GO())
 bpy.context.scene.cycles.film_transparent_glass=True;lathe([(.48,2.8),(.62,3.05),(1.32,3.85),(1.42,4.5),(1.1,5.2),(.5,5.6),(0,5.68)],mat('wb','#fff8d0',.02,trans=1,ior=1.08,coat=1))
 e=2.2 if k=='yay' else .7 if k=='sad' else 1.3;f=mat('wf'+k,'#ffd84a',.2,emit=e,emitcol='#ffc428');sph((0,.1,4.25),.92,mat('wg'+k,'#ffe98a',.3,emit=e*.75,emitcol='#ffd040',coat=1),(1,.7,1));face((0,-.62,4.3),1.0,k,gap=.36)
 for s in(-1,1):tor((s*.36,-.78,4.32),.32,.04,K(),(math.pi/2,0,0))
 tube([(-.05,-.8,4.4),(.05,-.8,4.4)],.04,K());m=P('#6ad01c');sph((.2,.1,5.32),.22,m,(1,.4,.4),rot=(0,-.6,0));sph((-.18,.1,5.3),.2,m,(1,.4,.4),rot=(0,.6,0))
@cast
def rhonda(k):
 v=mat('vin','#0a0a10',.14,coat=1);area((-4,3,4),(0,0,2.5),3,700,'#ff2fa0',5);area((4,3,3),(0,0,2.5),3,700,'#38e0ff',5)
 lathe([(0,0),(1.35,.02),(1.5,.15),(1.05,.9),(.55,1.7),(.72,2.2),(.6,2.5),(.22,2.7),(.2,3.0)],v);tor((0,0,1.7),.56,.09,P('#ff2fa0'))
 for i in range(6):tor((0,0,.25+i*.16),1.47-.17*i,.012,mat('gr','#5a5a78',.2,metal=1))
 arms(v,2.35,.6,.15,k,spread=1.5,hand=P('#ff2fa0'));H['h-disc']();d=bpy.context.object
 o=[x for x in bpy.context.scene.objects if x.data and any(mm and mm.name.startswith('cd') for mm in getattr(x.data,'materials',[]))][0];o.location=(0,.1,4.2);o.scale=(.86,.86,1)
 for l in o.data.materials[0].node_tree.nodes:
  if l.type=='MATH' and l.operation=='SUBTRACT':l.inputs[1].default_value=4.2
 sph((0,.05,4.2),.72,mat('cf','#f6f4ff',.12,coat=1),(1,.45,1));face((0,-.32,4.3),.98,k,gap=.31,er=.17,iris='#c81e8a',lash=1,mouth=k!='',lid='#d050c8' if k!='yay' else 0)
 if not k:
  l=P('#ff1f6a');sph((-.09,-.36,3.86),.12,l,(1.2,.4,.7));sph((.09,-.36,3.86),.12,l,(1.2,.4,.7));sph((0,-.36,3.8),.13,l,(1.4,.4,.6))
 w=W();tor((0,.0,4.25),1.78,.1,w,(math.pi/2,0,0),(1,1,1.4))
 for s in(-1,1):cyl((s*1.7,-.05,4.15),.42,.34,P('#ff2fa0'),(0,math.pi/2,0),b=.09)
@cast
def orin(k):
 w=mat('dw','#f2f4f5',.28,coat=.7);o=OR();g=mat('dg','#5a646c',.35,coat=.4);d=K()
 cube((0,0,1.35),(2.1,1.4,1.5),w,b=.22);cube((0,-.72,1.5),(1.3,.08,.7),o,b=.08);text('01',.52,w,(0,-.8,1.5),depth=.03)
 for s in(-1,1):
  cube((s*.95,0,.3),(.62,1.6,.6),g,b=.24)
  for y in(-.5,0,.5):cyl((s*1.28,y,.3),.2,.08,o,(0,math.pi/2,0))
  cyl((s*1.15,0,1.75),.3,.3,g,(0,math.pi/2,0));z={'yay':2.7,'sad':.75}.get(k,1.15);tube([(s*1.25,0,1.75),(s*1.75,-.1,1.85 if k!='sad' else 1.5),(s*1.9,-.3,z)],.15,w);cube((s*1.9,-.35,z),(.44,.44,.36),o,b=.12)
 cyl((0,0,2.3),.32,.4,g);cube((0,0,3.45),(2.35,1.6,1.75),w,b=.36);cube((0,-.76,3.45),(1.95,.2,1.12),mat('vis','#1a1412',.06,coat=1),b=.16)
 e=mat('led','#ff8a20',.3,emit=5,emitcol='#ff7a10');Y=-.92
 for s in(-1,1):
  if k=='yay':arc(s*.5,3.5,.46,.24,Y,e,.07)
  elif k=='sad':tube([(s*.5-.2,Y,3.55-s*.1),(s*.5+.2,Y,3.55+s*.1*-1+.0)],.07,e)
  else:cube((s*.5,Y,3.58),(.32,.05,.42),e,b=.07)
 if k=='yay':arc(0,3.2,.5,.16,Y,e,.05,-1)
 elif k=='sad':arc(0,3.08,.5,.12,Y,e,.05,1)
 else:tube([(-.24,Y,3.14),(.24,Y,3.14)],.05,e)
 for s in(-1,1):cyl((s*1.22,0,3.45),.34,.2,o,(0,math.pi/2,0),b=.05)
 cyl((.6,0,4.55),.05,.6,g);sph((.6,0,4.95),.17,mat('lmp','#ff4a10',.2,emit=2.5));cube((-.35,0,4.36),(.9,.7,.12),o,b=.04)
 for i in range(5):cube((-.8+i*.4,-.74,.92),(.16,.05,.22),d if i%2 else mat('yl','#ffc020',.3),(0,.5,0),b=0)
@cast
def abyssa(k):
 bpy.context.scene.cycles.film_transparent_glass=True;j=mat('jl','#7a4aff',.08,trans=.55,ior=1.12,coat=1,emit=.35,emitcol='#6a3af0');ramp(j,[(0,'#38e8ff'),(.45,'#8a5aff'),(1,'#ff8ae0')],lo=2.6,hi=5.4)
 lathe([(1.7,2.95),(1.85,2.8),(1.9,3.05),(1.72,4.0),(1.2,4.85),(.5,5.25),(0,5.32)],j);gl=mat('rim','#7afcff',.2,emit=3,emitcol='#40f0ff')
 for i in range(14):a=i/14*2*math.pi;sph((math.cos(a)*1.86,math.sin(a)*1.86,2.92),.12,gl,seg=14)
 b=mat('ab','#1a1450',.14,coat=1);ramp(b,[(0,'#3a1a90'),(1,'#10104a')],lo=.3,hi=3);lathe([(0,.5),(.25,.6),(.45,1.2),(.5,1.8),(.42,2.3),(.25,2.6),(.2,3.0)],b);sph((0,-.1,3.55),1.0,mat('af','#e8dcff',.15,coat=1,sss=.3),(1,.85,.95))
 random.seed(6)
 for i in range(11):
  x=-1.5+i*.3;z=random.uniform(.0,.9);s=.16*random.choice([-1,1]);tube([(x*.8,.35,3.0),(x+s,.45,2.2),(x*1.1-s,.4,1.4),(x*1.2+s,.45,z+.35),(x*1.25,.4,z)],.1,mat('tn'+str(i%3),['#ff7ad8','#8a5aff','#38d8ff'][i%3],.1,coat=1,emit=.3),radii=[1,1.1,.9,.6,.2])
 arms(b,2.2,.45,.12,k,spread=1.5,hand=gl);face((0,-1.86,3.75),1.2,k,iris='#38d8ff',lash=1,lid='#7a3af0' if k!='yay' else 0,gap=.4);tube([(0,-.4,5.25),(-.1,-.9,5.75),(-.7,-1.3,5.7),(-1.15,-1.4,5.2)],.045,b);sph((-1.2,-1.4,5.05),.2,mat('lu','#fff8a0',.2,emit=7,emitcol='#ffec60'))
@cast
def moss(k):
 st=mat('stone','#9aa4a0',.75);noisecol(st,'#7a8482','#c0c8c0',2.6,8,.3,.7,bump=.25);g=mat('mossy','#6aa82a',.9,sss=.2);noisecol(g,'#3f7a14','#a4d844',7,6,.35,.65,bump=.5)
 o=mb([(0,0,1.2,2.1),(-.6,0,.75,1.5),(.65,0,.8,1.5),(0,0,2.6,1.75),(.1,0,3.4,1.5)],st,.07);random.seed(9)
 for i in range(260):
  a=random.uniform(0,6.28);t=random.random();r=1.12*math.sqrt(t)*1.0;x,y=math.cos(a)*r,math.sin(a)*r*.9;z=3.72+math.sqrt(max(0,1.25-r*r))*.78
  if y<-.62 and z<4.25:continue
  sph((x,y,z),random.uniform(.13,.22),g,seg=10)
 for i in range(60):sph((random.uniform(-.32,.32),random.uniform(-.25,.25),4.95+random.uniform(-.1,.32)),.17,g,seg=10)
 for i in range(120):
  a=random.uniform(-3.6,.45);sph((math.cos(a)*1.42,math.sin(a)*1.3,2.12+math.cos(a*3)*.08+random.uniform(-.13,.13)),random.uniform(.1,.17),g,seg=10)
 tube([(-.55,-.1,5.4),(.5,-.3,5.0)],.045,mat('stick','#7a4a28',.6));sph((-.6,-.1,5.42),.12,P('#ff5a6a'))
 y=-1.2
 if k=='sad':face((0,y,3.25),1.0,k,gap=.38)
 else:
  for s in(-1,1):arc(s*.38,3.32,.34,.14,y-.02,ink(),.055,1 if k=='yay' else -1)
  if k=='yay':face((0,y,3.28),1.0,'yay',gap=9)
  else:arc(0,2.86,.5,.12,y-.02,ink(),.05,-1)
 for s in(-1,1):tor((s*.38,y-.08,3.3),.31,.035,GO(),(math.pi/2,0,0));sph((s*.72,y+.12,2.98),.17,P('#ffb0a8',.6),(1.2,.3,.7))
 tube([(-.08,y-.12,3.34),(.08,y-.12,3.34)],.035,GO())
 z=2.35 if k=='yay' else 1.35;p=(1.0,-1.55,z);lathe([(0,0),(.22,.02),(.4,.25),(.44,.5),(.4,.5),(.34,.25),(0,.1)],P('#e8f4f0',.12),p=p);cyl((1.0,-1.55,z+.42),.38,.03,P('#8aba3a'),b=0);sph((1.0,-1.35,z+.05),.26,st);sph((-1.05,-1.2,1.35),.3,st)
 for i in(-1,1):tube([(1+i*.12,-1.55,z+.6),(.92+i*.12,-1.55,z+.85),(1.08+i*.12,-1.55,z+1.1)],.035,mat('stm','#ffffff',1,alpha=.5,emit=.5),radii=[1,1.2,.1])
 for x,z,s in((-1.35,.42,1),(-1.05,.3,.7)):cyl((x,-1.35,z),.08*s,.4*s,W());sph((x,-1.35,z+.2*s),.24*s,P('#e83a2c'),(1,1,.7))
# ---------- the cousins ----------
def fishy(c1,c2,c3,sc,k,spots=None):
 m=mat('fi'+c1,c1,.12,coat=1,sss=.25);ramp(m,[(0,c3),(.4,c1),(1,c2)],lo=2.6-1.6*sc[2],hi=2.6+1.6*sc[2]);sph((0,0,2.6),1.6,m,sc);return m
def fin3(m,pts,p,rot=0,d=.08):shape(pts,d,m,p,(math.pi/2,rot,0),b=.05,bez=True)
@cast
def gil(k):
 m=fishy('#ff8a1e','#ffd87a','#e8480a',(1.05,.8,1),k);f=P('#ff5a14');fin3(f,[(-.7,0),(-.5,.9),(.3,1.1),(.8,.5),(.6,0)],(0,.1,3.95));fin3(f,[(0,0),(.7,.75),(1.1,.6),(.8,0),(1.1,-.6),(.7,-.75)],(1.45,.1,2.6))
 for s in(-1,1):fin3(f,[(0,0),(.7,.25),(.6,-.4),(.1,-.35)],(.15 if s>0 else -1.55,-.9,2.0),.2)
 for i in range(3):tube([(.55+i*.28,-1.22+.12*i,1.8),(.72+i*.28,-1.25+.16*i,2.6),(.55+i*.28,-1.2+.14*i,3.35)],.045,W())
 face((-.35,-1.32,2.85),1.35,k,gap=.38,brow=.1 if not k else None);bow=P('#1e78d8');shape([(-.42,.22),(-.42,-.22),(0,0),(.42,-.22),(.42,.22),(0,0)],.1,bow,(-.35,-1.15,1.5),b=.04)
@cast
def bubba(k):
 m=fishy('#58b81e','#c8f070','#2f7a10',(1.28,.95,1.2),k);b=P('#e8f8b8',.3);sph((-.1,-.55,1.95),1.2,b,(1.1,.8,.95));random.seed(2)
 for i in range(34):
  a=random.uniform(0,6.28);h=random.uniform(-.2,.95);r=math.cos(h*1.4);x,z=math.cos(a)*r*2.0,2.6+math.sin(h*1.4)*1.85;y=-abs(math.sin(a))*.9*r
  if y<-.7 and z<3.6:continue
  cyl((x,y,z),.09,.34,P('#3f8a14'),(0,math.atan2(x,z-2.6),0),r2=.0,b=0)
 for s in(-1,1):fin3(P('#3f9a14'),[(0,0),(s*.7,.4),(s*.85,-.25),(s*.2,-.4)],(s*1.75,-.3,2.4))
 face((-.1,-1.5,3.05),1.45,k,gap=.48,er=.19,mw=.7)
 for s in(-1,1):sph((s*1.0-.1,-1.3,2.45),.24,P('#ffa8b0'),(1.2,.4,.7))
 lathe([(.72,4.3),(.75,4.6),(.55,4.95),(0,5.05)],P('#e8c878',.7));tor((0,0,4.35),.95,.14,P('#e8c878',.7),sc=(1,1,.5));tor((0,0,4.5),.76,.07,P('#e83a2c'))
@cast
def doug(k):
 m=fishy('#8a4ae0','#d8a8ff','#4a1a9c',(1.15,.85,.92),k);f=P('#ff4a9c');fin3(f,[(-.9,0),(-.7,.6),(-.35,.3),(0,.9),(.35,.35),(.75,.7),(.8,0)],(.1,.1,3.8));fin3(f,[(0,0),(.9,.95),(.7,.2),(1.2,0),(.7,-.2),(.9,-.95)],(1.5,.1,2.6))
 for s in(-1,1):fin3(f,[(0,0),(.7,.25),(.6,-.4),(.1,-.35)],(.15 if s>0 else -1.6,-.95,1.9),.2)
 if k:face((-.3,-1.36,2.85),1.4,k,gap=.4)
 else:
  face((-.3,-1.36,2.85),1.4,'',gap=.4,brow=-.14,lid='#6a2ac0',mouth=False);tube([(-.8,-1.4,2.2),(-.4,-1.5,2.02),(.05,-1.46,2.1),(.35,-1.3,2.45)],.07,ink())
  for x in(-.35,-.05):shape([(-.09,0),(.09,0),(0,-.2)],.03,W(),(x,-1.5,2.08),b=.01)
 H['h-tophat']()
 for o in list(bpy.context.scene.objects)[-3:]:o.location.z-=(T-3.95);o.location.x-=.2
@cast
def eiou(k):
 m=P('#ff5a9c',.12,sss=.3);f='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';text('E',5.2,m,(0,0,2.2),depth=.35,b=.2,font=f if os.path.exists(f) else None);
 for i,(c,x,z) in enumerate((('A',-2.0,3.6),('I',2.1,3.9),('O',2.15,1.2),('U',-2.1,1.0))):text(c,1.0,P(['#ffd21c','#38c8f0','#7ed321','#a06bff'][i]),(x,-.3,z),(math.pi/2,[.2,-.2,.15,-.15][i],0),depth=.12,b=.05)
 face((-.35,-.65,2.75),1.35,k,iris='#c81e6a',lash=1,gap=.42,mouth=True)
 for i in range(7):sph((-.95+i*.32,-.45,4.42+.1*math.sin(i*2)),.24,P('#ffe8f4'),seg=20)
@cast
def brick(k):
 m=mat('bk','#d8602a',.75);n=m.node_tree.nodes;l=m.node_tree.links;b=n.new('ShaderNodeTexBrick');b.inputs['Color1'].default_value=hexc('#d85a24');b.inputs['Color2'].default_value=hexc('#b84414');b.inputs['Mortar'].default_value=hexc('#f0dcc8');b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=1.0;b.inputs['Row Height'].default_value=.45;b.inputs['Mortar Size'].default_value=.035
 g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');c=n.new('ShaderNodeCombineXYZ');l.new(g.outputs['Position'],s.inputs[0]);l.new(s.outputs['X'],c.inputs[0]);l.new(s.outputs['Z'],c.inputs[1]);l.new(c.outputs[0],b.inputs['Vector']);l.new(b.outputs[0],n['Principled BSDF'].inputs['Base Color'])
 cube((0,0,2.3),(3.0,1.6,3.6),m,b=.18);arms(m,2.2,1.5,.3,k,spread=.8);face((0,-.88,2.75),1.6,k,gap=.46,brow=-.12 if not k else None,mw=.6);H['h-cone']()
 for o in list(bpy.context.scene.objects)[-4:]:o.location.z-=(T-4.25)
 for s in(-1,1):cube((s*.75,-.1,.28),(.8,1.7,.5),K(),b=.15)
@cast
def knott(k):
 bpy.context.scene.cycles.film_transparent_glass=True;g=mat('gh','#b8a8ff',.12,trans=.35,ior=1.05,coat=1,emit=.3,emitcol='#8a6aff');v=lathe([(1.5,.35),(1.55,1.2),(1.45,2.6),(1.05,3.7),(0,4.2)],g)
 for i in range(8):a=i/8*2*math.pi;sph((math.cos(a)*1.35,math.sin(a)*1.35,.4),.36,g)
 s=mat('steel','#c8d4e0',.16,metal=1);lathe([(1.4,2.95),(1.42,3.6),(1.1,4.3),(.5,4.75),(0,4.85)],s);tube([(0,-.4,4.7),(0,.1,5.35),(0,.8,5.5),(0,1.2,4.9)],.3,P('#8a4af0',.6),radii=[.5,1,1.1,.4]);tor((0,0,2.98),1.42,.1,GO());face((0,-1.5,2.45),1.35,k,lid='#a08af0' if k!='yay' else 0,gap=.4,mw=.35);text('k',1.1,GO(),(0,-1.62,1.15),depth=.05)
@cast
def teh(k):
 cs=['#0fa89a','#ffb020','#ff5a7a']
 for i,(c,x,z,r) in enumerate((('T',-1.25,1.35,.12),('E',1.2,1.15,-.16),('H',0,2.9,.06))):
  cube((x,0,z),(2.1,1.3,2.1),mat('tl'+c,cs[i],.18,coat=1),(0,r,0),b=.25)
  if i<2:text(c,1.7,W(),(x,-.68,z),(math.pi/2,r,0),depth=.06,b=.03)
 face((0,-.72,3.05),1.45,k,gap=.4,iris='#0a7a70');k0=mat('ph','#16202c',.4,coat=.5);shape([(-1.9,0),(-1.2,.35),(-.7,1.15),(0,1.35),(.7,1.15),(1.2,.35),(1.9,0),(0,-.12)],.5,k0,(0,-.1,4.05),b=.1,bez=True);text('?!',.62,W(),(0,-.5,4.6),depth=.03);sph((.72,-.92,3.02),.01,k0)
@cast
def auto(k):
 b=mat('ac','#4a2a9c',.2,coat=1);ramp(b,[(0,'#2a1068'),(1,'#8a5af0')],lo=.6,hi=4.6);cube((0,0,2.75),(4.3,1.3,3.2),b,b=.35);cube((0,-.64,2.8),(3.6,.12,2.5),mat('scn','#160a38',.06,coat=1),b=.14);e=mat('ae','#ffffff',.2,emit=2.2);r=mat('ar','#ff3a4a',.2,emit=4,emitcol='#ff2030')
 for s in(-1,1):
  if k=='sad':tube([(s*.75-.3,-.75,3.05),(s*.75+.3,-.75,3.05)],.08,e)
  else:cube((s*.75,-.74,3.15),(.62,.06,.5),e,(0,s*.32,0),b=.1);cube((s*.68,-.79,3.1),(.2,.05,.24),mat('scn','#160a38',.06,coat=1),b=.04)
 tube([(-1.3+i*.13,-.76,2.15+.11*math.sin(i*1.6)*(1 if k!='sad' else .3)) for i in range(21)],.055,r);text('fixed it',.36,e,(.95,-.74,3.72),depth=.01,b=0)
 for s in(-1,1):tube([(s*1.1,0,1.2),(s*1.4,0,.7),(s*1.9,0,.15)],.17,K());tube([(s*2.1,0,3.2),(s*2.5,-.2,2.6),(s*2.45,-.5,2.0 if k!='yay' else 4)],.15,b);sph((s*2.45,-.5,2.0 if k!='yay' else 4),.24,r)
 tube([(1,0,4.3),(1.2,0,4.9)],.05,K());sph((1.2,0,5.0),.17,r);tube([(-1,0,4.3),(-1.2,0,4.9)],.05,K());sph((-1.2,0,5.0),.17,r)
def go(n,k):
 reset();studio();camera();CAST[n](k);render('b/z-'+n+('-'+k if k else ''),480,560,48,q=90)
if __name__=='__main__':
 os.makedirs('out/b',exist_ok=True);a=sys.argv[1:];ms=['']
 if a and a[0]=='all':ms=['yay','sad'];a=a[1:]
 for n in(a or list(CAST)):
  for k in ms:
   try:go(n,k)
   except Exception as e:
    import traceback;print('FAIL',n,k,e);traceback.print_exc()

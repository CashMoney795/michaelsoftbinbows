from props import *
def hillf(x,y):return 1.15*math.sin(x*.16+.6)*math.cos(y*.11)+.55*math.sin(x*.33+y*.21)+.045*y-1.1
def blades(fn,n,x0,x1,y0,y1,seed=1,cond=None):
 r=np.random.default_rng(seed);t=r.uniform(0,1,n)**2.0;y=y0+(y1-y0)*t;x=r.uniform(x0,x1,n)*(1+.0*y);return[(a,b,fn(a,b)) for a,b in zip(x,y) if not cond or cond(a,b)]
def common(c=(0,-14,3.4),to=(0,20,4.2),lens=26):cam(c,to,lens)
def morning():
 world('#1478dc','#8fd8ff','#eafaff',1.0);sun((.72,.0,-.75),4.2,'#fff2d0',.03);common()
 fn=lambda x,y:hillf(x,y)-2.2*math.exp(-((x-2-.25*y)/(3.2+.12*y))**2)
 g=gm('#3a9a0c','#b4ee38',.5);land(fn,-46,46,-14,70,190,g);grass(blades(fn,130000,-26,26,-13.5,30),gm('#4aa810','#c8f850',.9),.3,.018,.4);water(-1.55,col='#18a8e0',n=160,amp=.03)
 for x,y,h,w in((-13,46,13,1.7),(-9.5,49,18,2.1),(-5.6,47,10,1.4),(-17,52,9,1.6),(16,55,14,1.8),(20,52,9,1.5),(12.6,57,20,2.0)):tower((x,y,.5),w,w,h)
 for x,y,h,s in((8,26,7,2.0),(-20,30,8,2.4),(24,34,9,2.6),(15,40,8,2)):turbine((x,y,fn(x,y)),h,s,x)
 for i,(x,y) in enumerate(((-7,9),(-9.4,12),(9.5,11),(13,14),(-15,16),(18,20))):tree((x,y,fn(x,y)-.1),1.35,seed=i)
 for i,(x,y,z,s) in enumerate(((-17,50,17,3.2),(9,60,22,4),(27,58,15,3),(-32,60,22,4),(-3,66,27,3))):cloud((x,y,z),s,i)
 hotair((-8.2,18,8.6),1.25);hotair((13.5,34,13),1.2,('#22a8f0','#ffffff','#7ed321'))
 for x,y,z,r in((-4.4,-5,4.2,.75),(5.2,-4,5.6,1.05),(8.5,0,3.0,.7),(-7.6,-1,6.8,.55),(2.0,3,8.0,.5),(-2.2,6,6.2,.35),(6.5,5,8.7,.8)):bubble((x,y,z),r)
def sunset():
 world('#7a3fa8','#ff8a5a','#ffe0a0',1.0,low='#c8506a');sun((1.38,0,.35),4.5,'#ffb060',.05);common((0,-14,3.0),(0,20,4.6))
 water(-.9,mat('sw','#c84a78',.07,coat=1,metal=.35),n=230,amp=.07);sph((-9,74,8.5),6.2,mat('sun','#fff0b0',1,emit=5,emitcol='#ffd070'))
 fn=lambda x,y:-1.4+3.4*math.exp(-(((x-13)/6)**2+((y-14)/9)**2))+3.0*math.exp(-(((x+15)/5)**2+((y-10)/8)**2));land(fn,-40,40,-14,60,120,mat('sand','#f0b070',.8));p=blades(fn,26000,-26,26,-2,30,2,lambda x,y:fn(x,y)>-.3);grass(p,gm('#7a8a1c','#ffd050',.9),.5,.04)
 for i,(x,y,s,l) in enumerate(((-12.5,6,1.5,.5),(-15,9,1.8,-.4),(11,9,1.6,-.6),(14.5,11,2.0,.4),(17,8,1.4,.3))):palm((x,y,fn(x,y)),s,l,i)
 for i,(x,y,z,s) in enumerate(((-20,60,15,3.4),(8,64,20,4),(24,60,13,3),(-2,66,25,2.4))):cloud((x,y,z),s,i+4,mat('cs','#ffb8a0',1,emit=.4,emitcol='#ff9a80'))
 for x,y,z,r in((-5.4,-4,4.8,.8),(5,-3,6.2,.95),(8.8,0,3.4,.6),(-8,2,7.4,.6),(1.6,5,8.8,.5)):bubble((x,y,z),r,'#fff0d8')
 for i in range(9):tube([(-3+i*1.5-.5,30+i,9+math.sin(i*2)*1.4+.25),(-3+i*1.5,30+i,9+math.sin(i*2)*1.4),(-3+i*1.5+.5,30+i,9+math.sin(i*2)*1.4+.25)],.05,K())
def palm(p,s,lean,seed=0):
 r=random.Random(seed);top=(p[0]+lean*2*s,p[1],p[2]+3.4*s);tube([p,(p[0]+lean*.4*s,p[1],p[2]+1.3*s),(p[0]+lean*1.2*s,p[1],p[2]+2.5*s),top],.13*s,mat('pb','#9a6a3c',.8),radii=[1.5,1.1,.9,.8]);m=gm('#2f8a1c','#a8d83a',2)
 for i in range(11):
  a=i/11*6.28+r.uniform(-.2,.2);n=9;v=[];f=[]
  for k in range(n):
   t=k/(n-1);R=1.9*s*t;z=top[2]+.55*s*math.sin(t*2.2)-1.0*s*t*t;w=.26*s*math.sin(math.pi*min(1,t*.93+.07));cx=top[0]+math.cos(a)*R;cy=top[1]+math.sin(a)*R;v+=[(cx-math.sin(a)*w,cy+math.cos(a)*w,z-.12*s*0-w*.45),(cx,cy,z),(cx+math.sin(a)*w,cy-math.cos(a)*w,z-w*.45)]
   if k:b=(k-1)*3;f+=[(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
  mesh(v,f,m)
def aurora():
 world('#030b2c','#0a3a5c','#2ab890',.9,low='#0a4a5a',horizon=.49);area((0,40,30),(0,0,0),30,9000,'#5affc0');area((-6,-16,14),(0,4,0),8,900,'#a8d8ff');common()
 for j,(c,z0,ph) in enumerate((('#38ffb0',13,0),('#8a6aff',18,1.6),('#30d8ff',22,3))):
  m=bpy.data.materials.new('au');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');mx=n.new('ShaderNodeMixShader');t=n.new('ShaderNodeBsdfTransparent');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=hexc(c);e.inputs[1].default_value=1.0;tc=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],s.inputs[0]);l.new(s.outputs['Z'],r.inputs[0]);q=r.color_ramp.elements;q[0].position=0;q[0].color=(.0,)*4;a=q.new(.18);a.color=(.62,)*4;q[-1].position=1;q[-1].color=(0,0,0,0);l.new(r.outputs[0],mx.inputs[0]);l.new(t.outputs[0],mx.inputs[1]);l.new(e.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],o.inputs[0]);N=90;v=[];f=[]
  for i in range(N):x=-60+i*120/N;y=62+j*3+4*math.sin(i*.16+ph)+2*math.sin(i*.37+ph);z=z0-4+1.3*math.sin(i*.1+ph)+.5*math.sin(i*.9);v+=[(x,y,z),(x,y+1,z+20+j*3)]
  for i in range(N-1):f.append((2*i,2*i+2,2*i+3,2*i+1))
  mesh(v,f,m)
 random.seed(5);st=mat('str','#ffffff',emit=6)
 for i in range(170):sph((random.uniform(-70,70),84,random.uniform(12,52)),random.uniform(.05,.15),st,seg=6)
 fn=lambda x,y:hillf(x,y)-2.4*math.exp(-((x-1)/(5+.15*y))**2);land(fn,-46,46,-14,60,150,gm('#0a3a3a','#1f8a6a',.5));grass(blades(fn,90000,-26,26,-13.5,26),gm('#0a5a4a','#4af0a8',.9),.32,.019,.4);water(-1.5,mat('nw','#0a3a5a',.03,coat=1,metal=.5),n=160,amp=.03)
 r=np.random.default_rng(3);lt=mat('gl','#c8ffe8',.2,emit=9,emitcol='#8affd0')
 for i in range(46):x=r.uniform(-15,15);y=r.uniform(-9,16);sph((x,y,max(-1.4,fn(x,y))+r.uniform(.4,2.6)),r.uniform(.03,.08),lt,seg=8)
 for i,(x,y) in enumerate(((-8,8),(-11,11),(10,10),(14,13),(-17,16))):pine((x,y,fn(x,y)),2.4+i%3*.5)
 for x,y,z,q in((-4.8,-5,4.4,.8),(5.4,-4,5.8,.9),(8.4,0,3.4,.55),(-7.8,1,7.2,.6)):bubble((x,y,z),q,'#d8fff0')
 dome((3.5,40,0),4)
def pine(p,h,m=None):
 m=m or gm('#0a4a3a','#2a9a70',2);cyl((p[0],p[1],p[2]+.2),.12,.6,mat('bark','#8a5a34',.8))
 for i in range(4):t=i/4;cyl((p[0],p[1],p[2]+.6+h*t*.75),h*.33*(1-t*.72),h*.42,m,r2=.02,b=0,v=20)
def dome(p,r):
 bpy.data;g=mat('dg2','#a8f0ff',.03,trans=.9,ior=1.05,coat=1);sph(p,r,g,(1,1,.8));e=mat('dl','#fff0b0',emit=4)
 for i in range(5):tower((p[0]-r*.6+i*r*.3,p[1],p[2]),r*.1,1,r*(.35+.12*(i%3)),mat('dtw','#d8f8ff',.2,emit=.8,emitcol='#8ae8ff'))
def meadow():
 world('#2aa0d8','#a8ecec','#fbffe0',1.05);sun((.8,0,.6),4.4,'#fff6c8',.03);common((0,-14,2.2),(0,20,4.0))
 fn=lambda x,y:hillf(x,y)*.8-.9;land(fn,-46,46,-14,70,150,gm('#4aa80c','#c8f048',.5));grass(blades(fn,130000,-26,26,-13.6,30,4),gm('#58b810','#dcff68',.9),.5,.02,.45)
 r=np.random.default_rng(8);cs=['#ffffff','#ffd21c','#ff7ab8','#a06bff']
 for i in range(150):
  t=r.uniform(0,1)**1.7;y=-9+t*30;x=r.uniform(-16,16)*(1+t);z=fn(x,y);h=r.uniform(.6,1.0);tube([(x,y,z),(x+.05,y,z+h)],.018,P('#4a9a14'));c=cs[i%4];s=r.uniform(.13,.2)
  for k in range(7):a=k/7*6.28;sph((x+.05+math.cos(a)*s,y-.03,z+h+math.sin(a)*s),s*.72,P(c,.4,sss=.3),(1,.35,1),seg=8)
  sph((x+.05,y-.1,z+h),s*.6,P('#ffb000',.5),seg=8)
 for x,z,s,q in((-3.9,1.5,1.3,0),(4.6,1.2,1.1,1)): # giant dandelions, close
  y=-7;tube([(x,y,-2),(x+.15,y,z*.6),(x,y,z+1.6)],.05,P('#6ab81a'));c=(x,y,z+1.6);sph(c,.12*s,P('#c8a060'));N=150;f=mat('fl','#ffffff',.6,emit=.35)
  for i in range(N):a=2.399963*i;w=1-2*(i+.5)/N;R=math.sqrt(1-w*w);d=(math.cos(a)*R,math.sin(a)*R,w);e=tuple(c[k]+d[k]*.72*s for k in range(3));tube([c,e],.005,f);sph(e,.05*s,f,(1,1,.6),seg=6)
 for i,(x,y) in enumerate(((-10,14),(-13,17),(12,16),(16,20),(20,17))):tree((x,y,fn(x,y)-.1),1.6,'#3a9a14','#d0f050',i)
 for i,(x,y,z,s) in enumerate(((-18,55,16,3),(10,60,20,3.6),(28,58,14,3))):cloud((x,y,z),s,i+8)
 for x,y,z,q in((-2.6,-4,5.2,.6),(3.4,-3,6.6,.8),(8.6,1,5.0,.6),(-8,2,8,.7),(0.6,6,8.6,.5)):bubble((x,y,z),q)
def gum():
 world('#8a6af8','#ffb0e0','#fff4d8',1.05,low='#ff9ad0');sun((.8,0,-.6),3.6,'#fff0e8',.05);common()
 fn=lambda x,y:hillf(x,y)-1.6*math.exp(-((x-1)/(4+.1*y))**2);m=mat('gumg','#ff9ad0',.25,coat=1,sss=.4);land(lambda x,y:fn(x,y),-46,46,-14,70,150,m);water(-1.5,mat('gw','#a890ff',.05,coat=1,metal=.2),n=150,amp=.03)
 random.seed(3);cs=['#ff5aa8','#ffffff','#ffd84a','#8ae0ff','#b48aff']
 for i in range(170):
  t=random.random()**1.6;y=-9+t*30;x=random.uniform(-15,15)*(1+t);q=random.uniform(.12,.42);z=fn(x,y)
  if z>-1.3:sph((x,y,z+q*.5),q,P(cs[i%5],.08,sss=.3),seg=20)
 for i,(x,y,h) in enumerate(((-9,9,4.5),(-13,13,6),(10,11,5),(14.5,14,6.5),(-19,18,6))):
  z=fn(x,y);cyl((x,y,z+h/2),.14,h,W());c=(x,y-.05,z+h);cc=cs[[0,3,4,2,0][i]];sph(c,1.35,P(cc,.06),(1,.35,1));tube([(c[0]+math.cos(a*.5)*(.12+a*.075),c[1]-.47,c[2]+math.sin(a*.5)*(.12+a*.075)) for a in range(16)],.09,W())
 for i,(x,y,z,s) in enumerate(((-17,52,16,3.6),(9,60,21,4.2),(27,56,14,3.2),(-3,66,27,3))):cloud((x,y,z),s,i,mat('cg','#ffe0f4',1,emit=.4,emitcol='#ffc8ec'))
 for x,y,z,q in((-4.6,-5,4.6,.85),(5.2,-4,6.0,1.0),(8.4,0,3.4,.65),(-7.8,1,7.4,.6),(1.6,4,8.4,.5)):bubble((x,y,z),q,'#fff0fc')
 hotair((-7,24,10),1.5,('#ff5aa8','#ffffff','#b48aff'))
def snow():
 world('#3a88d0','#b8e0f8','#ffffff',1.05,low='#d8ecf8');sun((1.0,0,.7),3.4,'#fff4e0',.03);common((0,-14,3.0),(0,20,4.0))
 fn=lambda x,y:hillf(x,y)-1.7*math.exp(-((x-2-.2*y)/(3.4+.1*y))**2);m=mat('snow','#f4faff',.55,sss=.35,coat=.2);land(fn,-46,46,-14,70,170,m);ic=mat('ice','#8ad0f0',.03,coat=1,trans=.4,ior=1.2);land(lambda x,y:-1.45,-40,40,-14,70,4,ic)
 random.seed(2)
 for i in range(20):x=random.choice([-1,1])*random.uniform(7,24);y=random.uniform(6,26);snowpine((x,y,fn(x,y)-.1),random.uniform(2.4,4.2))
 ig=mat('ig','#c8ecff',.12,trans=.35,ior=1.15,coat=1,sss=.3);sph((-5.2,5,fn(-5.2,5)),1.9,ig,(1,1,.95));cyl((-4.3,3.4,fn(-4.3,3.4)+.45),.72,1.2,ig,(math.pi/2,0,-.5),b=.1);cyl((-4.12,2.75,fn(-4.3,3.4)+.45),.5,.1,K(),(math.pi/2,0,-.5))
 snowman((6.4,2.5,fn(6.4,2.5)),1.15)
 for i,(x,h) in enumerate(((-24,17),(-12,23),(4,19),(18,25),(32,18))):
  q=noisecol(mat('mt','#a8cce8',.7),'#7aa4c8','#d8ecf8',.35,8,bump=.6);cyl((x,62,h*.35),h*.75,h,q,r2=.02,b=0,v=7);cyl((x,61.9,h*.68),h*.285,h*.36,m,r2=.02,b=0,v=7)
 for x,y,z,q in((-4.6,-5,5,.7),(5.0,-4,6.2,.85),(8.6,0,4.2,.6),(1.6,4,8.4,.45)):bubble((x,y,z),q)
 for i in range(140):sph((random.uniform(-12,12),random.uniform(-9,14),random.uniform(0,13)),random.uniform(.03,.07),mat('sf','#ffffff',1,emit=.7),seg=6)
def snowpine(p,h):
 g=gm('#1f6a4a','#4aa87a',2);s=mat('snow','#f4faff',.55,sss=.35,coat=.2);cyl((p[0],p[1],p[2]+.2),.14,.6,mat('bark','#8a5a34',.8))
 for i in range(4):
  t=i/4;z=p[2]+.6+h*t*.75;r=h*.33*(1-t*.72);cyl((p[0],p[1],z),r,h*.42,g,r2=.02,b=0,v=18);cyl((p[0],p[1],z+.06*h),r*.78,h*.33,s,r2=.02,b=0,v=18)
def snowman(p,s):
 m=mat('snow','#f4faff',.55,sss=.35,coat=.2)
 for z,r in((.7,.85),(1.85,.62),(2.75,.45)):sph((p[0],p[1],p[2]+z*s),r*s,m)
 q=(p[0],p[1],p[2]+2.78*s)
 for d in(-1,1):sph((q[0]+d*.16*s,q[1]-.4*s,q[2]+.08*s),.055*s,K());tube([(p[0]+d*.5*s,p[1],p[2]+2*s),(p[0]+d*1.2*s,p[1]-.1,p[2]+2.5*s)],.04*s,mat('bark','#8a5a34',.8))
 cyl((q[0],q[1]-.6*s,q[2]-.03*s),.08*s,.45*s,P('#ff7a10'),(math.pi/2,0,0),r2=.01,b=0);tor((p[0],p[1],p[2]+2.38*s),.42*s,.13*s,P('#f03a30',.6))
 for z in(1.6,1.95):sph((p[0],p[1]-.6*s,p[2]+z*s),.06*s,K())
def reef():
 world('#28d0e0','#0a80c8','#0a4a9a',.85,low='#083a70',horizon=.38);area((0,-12,9),(0,4,0),7,900,'#fff0d8');common((0,-14,3),(0,20,4.2));sun((.35,0,.4),2.8,'#c8fff8',.1);area((0,-10,16),(0,4,0),14,1700,'#a8fff4')
 fn=lambda x,y:hillf(x,y)*.7-1.2;m=noisecol(mat('rs','#f0d8a0',.85),'#d8b070','#fff0c8',1.2,6,bump=.25);land(fn,-46,46,-14,70,150,m);cs=['#ff5a7a','#ff9a3c','#c06bff','#ffd23f','#ff7ad0','#38d8c8'];random.seed(11)
 for i in range(76):
  t=random.random();y=-8+t*24;x=random.choice([-1,1])*random.uniform(3.6,15)*(1+t*.6);z=fn(x,y);s=random.uniform(1.1,2.7);k=i%4;c=cs[i%6]
  if k==0:coral((x,y,z),s,c,i,9)
  elif k==1:o=sph((x,y,z+.2*s),.7*s,noisecol(mat('br'+c+str(i),c,.6,coat=.3),c,'#ffffff',9/s,2,.45,.75,bump=.6),(1,1,.75))
  elif k==2:
   for j in range(6):tube([(x+j*.16,y,z),(x+j*.16+.15*math.sin(j),y,z+.8*s),(x+j*.16-.12,y,z+1.6*s),(x+j*.16+.1,y,z+2.3*s)],.07,mat('kelp','#4ac83a',.3,coat=.6,sss=.2),radii=[1,1.2,1,.3])
  else:
   for j in range(5):cyl((x+math.cos(j*1.3)*.32*s,y+math.sin(j*1.3)*.3*s,z+.4*s),.17*s,(.6+.2*(j%3))*s,mat('tubec'+c,c,.4,sss=.2,coat=.5),b=.04)
 for i in range(34):fishlet((random.uniform(-15,15),random.uniform(2,18),random.uniform(2.5,11)),random.uniform(.7,1.5),cs[i%4],random.choice([-1,1]))
 for x,y,z,s in((-5.4,-4,4.6,1.7),(6.0,-3,6.0,1.9)):fishlet((x,y,z),s,'#ff7a1e' if x<0 else '#ffd23f',1 if x<0 else -1)
 for i in range(5):
  o=cyl((-10+i*5.5,18,12),1.1,40,mat('ray','#ffffff',1,alpha=.045,emit=.5),(0,.25-.02*i,0),r2=2.2,b=0)
 for i in range(44):bubble((random.uniform(-12,12),random.uniform(-6,10),random.uniform(0,12)),random.uniform(.06,.34))
def metro():
 world('#0c0a34','#5a2a9c','#ff7a8a',.9,low='#1a1046',horizon=.52);area((0,-12,18),(0,10,0),10,1300,'#b08aff');common((0,-14,3.2),(0,20,6))
 water(-1.0,mat('mw','#141a5a',.05,coat=1,metal=.6),n=200,amp=.04);random.seed(8);win=[mat('w1','#ffd76a',emit=3.2,emitcol='#ffc040'),mat('w2','#6ae8ff',emit=2.8,emitcol='#38d0ff'),mat('w3','#ff7ad0',emit=2.6,emitcol='#ff4ab8')];b=[mat('bd1','#0a0a22',.14,coat=1),mat('bd2','#1a1450',.12,coat=1,metal=.4),mat('bd3','#0a1e44',.1,coat=1,metal=.5)]
 for i in range(34):
  x=-34+i*2.05+random.uniform(-.4,.4);y=random.uniform(24,46);h=random.uniform(5,19)*(1.15 if abs(x)>7 else .7);w=random.uniform(.8,1.5);cube((x,y,h/2-1),(w*2,w*2,h),b[i%3],b=.12);wm=win[i%3]
  for r in range(int(h/.75)):
   for c in range(3):
    if random.random()<.55:cube((x+(c-1)*w*.55,y-w-.02,r*.72),(w*.3,.03,.3),wm,b=0)
  if i%4==0:tor((x,y,h-1),w*1.1,.06,wm)
 for j,(c,z) in enumerate((('#ff2fa0',1.4),('#8aff2a',2.4),('#38e0ff',.6))): # the ribbons
  tube([(-30+i*4,8+j*2+3*math.sin(i*.8+j),z+1.6*math.sin(i*.7+j*2)+1.0) for i in range(16)],.13-.02*j,mat('rb'+c,c,.15,emit=3.2,coat=1))
 for s,cx in((-1,-9.5),(1,9.8)): # swirls and speakers in silhouette
  for q in range(3):tube([(cx+s*(.2+a*.14)*math.cos(a*.55+q)*.9,1+q*.2,1.0+q*1.5+(.2+a*.14)*math.sin(a*.55+q)) for a in range(15)],.08,b[0],radii=[.2+.8*k/14 for k in range(15)])
  cube((cx+s*2.0,1.5,.5),(2.4,1.4,3.6),b[0],b=.15)
  for z in(-.1,1.3):cyl((cx+s*2.0,.75,z),.62 if z<0 else .42,.1,mat('spk','#2a2a50',.3,metal=.6),(math.pi/2,0,0));tor((cx+s*2.0,.7,z),.62 if z<0 else .42,.05,mat('rbx','#ff2fa0',emit=2.5),(math.pi/2,0,0))
 for i in range(50):sph((random.uniform(-14,14),random.uniform(-6,16),random.uniform(0,10)),random.uniform(.03,.1),win[i%3],seg=10)
 sph((9,70,20),4.2,mat('moon','#ffe8f0',1,emit=1.5,emitcol='#ffd0e8'))
def space():
 world('#02020f','#0c0a30','#2a1a5c',.8,low='#0a0826');sun((1.0,.1,-.9),4.4,'#fff0e0',.01);common((0,-14,3.2),(0,20,5));random.seed(4);st=mat('str','#ffffff',emit=7)
 for i in range(330):sph((random.uniform(-85,85),95,random.uniform(-6,62)),random.uniform(.05,.2),st,seg=6)
 pl=noisecol(mat('pl','#f2a65a',.7),'#b5562f','#ffe0b0',.16,5,.3,.7,distort=2);n=[x for x in pl.node_tree.nodes if x.type=='TEX_NOISE'][0];mp=pl.node_tree.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.25,.25,3.2);g=[x for x in pl.node_tree.nodes if x.type=='NEW_GEOMETRY'][0];pl.node_tree.links.new(g.outputs['Position'],mp.inputs[0]);pl.node_tree.links.new(mp.outputs[0],n.inputs['Vector']);sph((13,70,20),11,pl,seg=96)
 for i,(a,b_) in enumerate(((14,16.5),(17,18),(18.6,21))):o=lathe([(a,0),(b_,0),(b_,.05),(a,.05),(a,0)],mat('ring'+str(i),['#ffe2b0','#c89a70','#f4d0a0'][i],.8,alpha=.8),sub=False);o.location=(13,70,20);o.rotation_euler=(.35,-.3,0)
 fn=lambda x,y:hillf(x,y)*.6-1.2;land(fn,-46,46,-14,50,160,noisecol(mat('reg','#a8a4c0',.9),'#6a6688','#d8d4ec',1.4,8,bump=.4));w=W();o=OR()
 for i in range(16):x=random.uniform(-17,17);y=random.uniform(-4,16);r=random.uniform(.3,1.1);tor((x,y,fn(x,y)+.05),r,.14*r+.05,noisecol(mat('reg','#a8a4c0',.9),'#6a6688','#d8d4ec',1.4,8),sc=(1,1,.7))
 for x,y,r in((-9,9,2.4),(-13.5,12,1.7),(11,11,2.1)):sph((x,y,fn(x,y)),r,mat('hd','#e8fbff',.0,trans=1,ior=1.01,coat=1),(1,1,.85));tor((x,y,fn(x,y)+.15),r,.14,w);tree((x,y,fn(x,y)),r*.62,seed=int(r*10),n=16);cyl((x,y,fn(x,y)+.03),r*.9,.2,gm('#3a9a0c','#b4ee38',.9))
 for i in range(3):cyl((5.2+i*.0,6,fn(5.2,6)+.8+i*1.1),.62-.1*i,1.1,w if i%2==0 else o,b=.04)
 lathe([(.42,3.2),(.38,3.8),(0,4.7)],o,p=(5.2,6,fn(5.2,6)))
 for a in range(3):q=a*2.09+.5;shape([(0,0),(.7,-.1),(.0,1.2)],.08,o,(5.2+math.cos(q)*.55,6+math.sin(q)*.55,fn(5.2,6)+.2),(math.pi/2,0,q),b=.03)
 for x,y,z,q in((-4.8,-5,5.2,.7),(4.6,-3,7.0,.8),(-7.6,1,8,.5)):bubble((x,y,z),q,'#e0e0ff')
SK=dict(morning=morning,sunset=sunset,aurora=aurora,**{'th-meadow':meadow,'th-gum':gum,'th-snow':snow,'th-reef':reef,'th-metro':metro,'th-space':space})
if __name__=='__main__':
 a=sys.argv[1:];sc=float(a.pop(0)) if a and a[0][0].isdigit() else 1
 os.makedirs('raw/s',exist_ok=True);os.makedirs('out/s',exist_ok=True)
 for k in(a or list(SK)):
  try:reset();SK[k]();bpy.context.scene.view_settings.view_transform='AgX' if 0 else 'Standard';render('s/'+k,int(1600*sc),int(900*sc),int(20+8*sc),clear=False,q=82)
  except Exception as e:
   import traceback;print('FAIL',k,e);traceback.print_exc()

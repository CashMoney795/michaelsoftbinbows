from isles import *
def shot(name,fn,w=160,h=160,o=3.0,to=(0,0,1.2),up=2.2,spp=40,glass=False,q=90):
 reset();studio();cam((0,-20,to[2]+up),to,ortho=o);bpy.context.scene.cycles.film_transparent_glass=glass;fn();render(name,w,h,spp,q=q)
B={}
def bit(n,*a,**k):
 def d(f):B[n]=lambda:shot(n,f,*a,**k);return f
 return d
# chess pieces: pearl against midnight glass, and they all have feelings
def side(c):return (mat('wp','#fff8ee',.1,coat=1,sss=.35,irid=380),mat('wt','#ffb84a',.12,metal=1),INK) if c=='w' else (ramp(mat('bp','#1a2a8a',.08,coat=1,sss=.15),[(0,'#0a1240'),(.55,'#2238a8'),(1,'#5a7af8')],lo=0,hi=2.6),mat('bt','#38e0ff',.1,metal=.7,emit=.35),INK)
def base(m,t,s=1):lathe([(0,0),(.78*s,0),(.82*s,.12),(.74*s,.26),(.55*s,.34)],m);tor((0,0,.3),.62*s,.06,t)
def P_(c):
 m,t,_=side(c);base(m,t);lathe([(.5,.3),(.34,.6),(.3,.9),(.44,1.0)],m);sph((0,0,1.42),.62,m);face((0,-.58,1.45),.78,'',gap=.34,er=.2)
def R_(c):
 m,t,_=side(c);base(m,t);lathe([(.6,.3),(.5,.7),(.5,1.5),(.7,1.75),(.72,2.05),(0,2.05)],m)
 for i in range(6):a=i/6*6.283+.5;cube((math.cos(a)*.56,math.sin(a)*.56,2.18),(.32,.3,.34),m,(0,0,a),b=.07)
 tor((0,0,1.74),.66,.05,t);face((0,-.52,1.18),.8,'',gap=.32,brow=.0)
def N_(c):
 m,t,_=side(c);base(m,t);shape([(x*.92,y*.92) for x,y in((-.42,.3),(.5,.3),(.6,.95),(.5,1.55),(.2,2.05),(.12,2.45),(-.1,2.1),(-.42,1.85),(-.9,1.45),(-.88,1.18),(-.62,1.12),(-.24,1.28),(-.2,1.08),(-.42,.7))],.42,m,b=.16)
 for i in range(7):sph(((.6-.045*(i-1.5)**2*.9),0,.75+.24*i),.15,t,(1,1.7,1),seg=20)
 sph((-.24,-.38,1.6),.15,W(),(1,.4,1.2));sph((-.27,-.44,1.6),.08,K(),(1,.4,1.1));sph((-.3,-.48,1.64),.025,mat('gli','#ffffff',emit=1));sph((-.78,-.33,1.32),.04,K())
def BI(c):
 m,t,_=side(c);base(m,t);lathe([(.55,.3),(.34,.65),(.3,1.05),(.5,1.18),(.3,1.26),(.52,1.65),(.46,2.05),(.1,2.42),(0,2.45)],m);sph((0,0,2.52),.13,t);tor((0,0,1.18),.48,.05,t);cube((.24,-.3,2.1),(.08,.5,.5),t,(0,.6,0),b=.01);face((0,-.5,1.68),.66,'',gap=.32)
def Q_(c):
 m,t,_=side(c);base(m,t,1.04);lathe([(.6,.3),(.38,.7),(.32,1.2),(.52,1.32),(.36,1.42),(.5,1.75),(.62,2.05),(0,2.05)],m);tor((0,0,1.32),.5,.06,t)
 for i in range(8):a=i/8*6.283+.2;lathe([(.13,0),(.08,.2),(0,.34)],m,p=(math.cos(a)*.55,math.sin(a)*.55,2.0));sph((math.cos(a)*.58,math.sin(a)*.58,2.36),.085,t)
 sph((0,0,2.32),.24,m);sph((0,0,2.6),.12,t);face((0,-.5,1.72),.7,'',gap=.32,lash=1)
def K__(c):
 m,t,_=side(c);base(m,t,1.08);lathe([(.64,.3),(.42,.7),(.36,1.25),(.58,1.36),(.4,1.46),(.55,1.8),(.6,2.12),(.4,2.3),(0,2.36)],m);tor((0,0,1.36),.56,.065,t);tor((0,0,2.12),.58,.06,t);cube((0,0,2.66),(.13,.13,.52),t,b=.03);cube((0,0,2.7),(.42,.13,.13),t,b=.03);face((0,-.55,1.82),.74,'',gap=.32,brow=-.06)
for n_,f_ in dict(p=P_,r=R_,n=N_,b=BI,q=Q_,k=K__).items():
 for c_ in 'wb':
  B[f'c/{c_}{n_}']=(lambda f=f_,c=c_,n=n_:shot(f'c/{c}{n}',lambda:f(c),180,220,3.55,(0,0,1.35),3.2,40))
# blobs
def sym(i,k):
 w=mat('sy'+k,'#ffffff',.12,coat=1,emit=1.6 if k else .25);S=[[(16*math.sin(t)**3/17,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in[j/24*6.283 for j in range(24)]],[(0,1.05),(.38,.42),(.62,-.12),(.55,-.6),(.2,-.88),(-.2,-.88),(-.55,-.6),(-.62,-.12),(-.38,.42)],[(-.75,-.75),(-.8,.1),(-.35,.65),(.85,.85),(.68,-.3),(.1,-.72)],star(1,.5)][i]
 shape([(x*.52,y*.52) for x,y in S],.1,w,(0,-1.2,1.32),(math.pi/2-.12,0,0),b=.06)
for i_,(c_) in enumerate(('#f0304a','#1e9cf0','#6cc81a','#ffc018')):
 for k_ in('','yay'):
  def f(c=c_,k=k_):m=gel('bl'+c,c,c,c,'#ffffff',sss=.4);ramp(m,[(0,c),(.75,c),(1,'#fff4f4')],lo=.1,hi=2.7);sph((0,0,1.2),1.24,m,(1,1,.96));sym(['#f0304a','#1e9cf0','#6cc81a','#ffc018'].index(c),k)
  B[f'm/{i_}{k_[:1]}']=lambda f=f,i=i_,k=k_:shot(f'm/{i}{k[:1]}',f,112,112,2.7,(0,0,1.2),1.2,40)
@bit('m/4',112,112,2.7,(0,0,1.2),1.2)
def _():
 m=noisecol(mat('jk','#a8b4bc',.45,coat=.6),'#7a8890','#c8d4dc',1.6,4);sph((0,0,1.2),1.24,m,(1,1,.96));face((0,-1.18,1.25),1.35,'sad',gap=.33,er=.16,white=False)
@bit('m/5',112,112,2.7,(0,0,1.2),1.2)
def _():
 m=mat('rb','#ffffff',.05,coat=1,sss=.2,irid=500);ramp(m,[(0,'#8a4aff'),(.25,'#2f9cff'),(.45,'#28d890'),(.62,'#ffe030'),(.8,'#ff8a30'),(1,'#ff4aa8')],lo=0,hi=2.4);sph((0,0,1.2),1.24,m,(1,1,.96));sph((0,-1.05,1.25),.5,W(),(1,.4,1));shape(star(.42),.08,mat('sr','#ffb800',.1,coat=1),(0,-1.3,1.25),b=.04)
# plinkadilly
for k_,c_,e_ in(('b','#1e9cf0',0),('s','#ffb400',.25),('p','#5ac81a',.15),('l','#ff5ab0',1.4),('v','#a05aff',.2)):
 def f(c=c_,e=e_,k=k_):
  m=mat('pg'+c,c,.05,coat=1,sss=.35,emit=e);sph((0,0,1.2),1.15,m)
  if k=='s':
   for i in range(12):a=i/12*6.283;shape([(-.16,1.0),(.16,1.0),(0,1.42)],.1,mat('ry','#ff8a10',.15,coat=1,emit=.3),(0,.2,1.2),(math.pi/2,a,0),b=.03)
   face((0,-1.08,1.25),1.3,'',gap=.32,er=.17)
  if k=='p':shape(star(.55),.08,W(),(0,-1.12,1.2),b=.04)
  if k=='v':tor((0,0,1.2),1.3,.09,mat('go2','#ffe07a',.1,metal=1),(1.3,.3,0))
 B['k/'+k_]=lambda f=f,k=k_:shot('k/'+k,f,96,96,3.0,(0,0,1.2),0,40)
@bit('k/ball',72,72,2.4,(0,0,1.2),.6)
def _():sph((0,0,1.2),1.12,mat('bal','#ffffff',.06,coat=1,irid=420,sss=.2))
@bit('k/bucket',300,132,5.2,(0,0,.75),3)
def _():
 m=P('#ff5a3c',.1);lathe([(1.7,0),(1.8,.06),(2.2,1.2),(2.26,1.3),(2.1,1.3),(1.7,.2),(0,.15)],m);tor((0,0,1.32),2.2,.12,W())
 for i in range(18):a=i/18*6.283;sph((math.cos(a)*2.02,math.sin(a)*2.02,.68),.1,mat('bb','#fff0a0',emit=4,emitcol='#ffd040'),seg=12)
@bit('k/cannon',200,120,3.4,(.35,0,0),0)
def _():
 m=mat('cn','#f4f8fa',.12,coat=1);c=lathe([(.52,-.6),(.62,-.2),(.52,.6),(.5,1.5),(.62,1.6),(.62,1.82),(.42,1.82),(.4,1.2),(0,1.1)],m);c.rotation_euler=(0,math.pi/2,0)
 for x in(.35,.75,1.15):tor((x,0,0),.55,.06,P(['#ff5a3c','#ffc21c','#1e9cf0'][int(x*2.5)%3]),(0,math.pi/2,0))
# reel cousins symbols
@bit('r/fish',150,150,3.0,(0,0,1.2),.4)
def _():fishlet((-.15,0,1.2),2.35,'#ff7a1e',1)
@bit('r/shell',150,150,3.0,(0,0,1.2),.8)
def _():
 m=mat('she','#ff9ec9',.15,coat=1,sss=.4,irid=360)
 for i in range(9):a=(i-4)*.24;tube([(0,-.1,.15),(math.sin(a)*.8,-.28,.15+math.cos(a)*1.1),(math.sin(a)*1.25,0,.15+math.cos(a)*1.95)],.24,m if i%2==0 else mat('sh2','#ffd4e8',.15,coat=1,sss=.4),radii=[.3,.9,1])
 cube((0,-.05,.2),(.9,.4,.3),m,b=.12);sph((0,-.45,.55),.24,mat('prl','#ffffff',.05,coat=1,irid=420))
@bit('r/sun',150,150,3.0,(0,0,1.2),0)
def _():
 for i in range(12):a=i/12*6.283;shape([(-.2,.85),(.2,.85),(0,1.4)],.16,P('#ff8a10',.1),(0,.15,1.2),(math.pi/2,a,0),b=.05)
 sph((0,0,1.2),.95,P('#ffc81c',.08,sss=.3),(1,.6,1));face((0,-.56,1.25),1.2,'',gap=.3)
@bit('r/leaf',150,150,3.0,(0,0,1.2),0)
def _():
 m=gel('lf','#2f8a08','#6cc81a','#8ade2a','#d8ff70');shape([(0,-1.2),(.75,-.55),(.85,.3),(.35,1.05),(0,1.35),(-.35,1.05),(-.85,.3),(-.75,-.55)],.14,m,(0,0,1.2),(math.pi/2,.45,0),b=.14,bez=True);tube([(-.62,-.24,.1),(0,-.24,1.2),(.5,-.24,2.1)],.05,P('#e8ffb0'))
 for x,z,r in((.35,1.55,.13),(-.3,1.0,.1),(.1,.75,.07)):sph((x,-.3,z),r,mat('dew','#d8f8ff',.0,trans=.6,ior=1.2,coat=1))
@bit('r/wild',150,150,3.0,(0,0,1.2),0,glass=True)
def _():bubble((0,0,1.2),1.32,'#c8f4ff');shape(star(.8),.26,GO(),(0,.1,1.2),b=.1)
@bit('r/cloud',150,150,3.0,(0,0,1.2),.4)
def _():
 m=mat('gcl','#8a9cb0',.8,sss=.2)
 for x,z,r in((-.75,1.1,.55),(-.2,1.45,.7),(.45,1.35,.6),(.9,1.05,.45),(.1,1.0,.6)):sph((x,0,z),r,m)
 face((.05,-.72,1.25),1.0,'sad',gap=.3,er=.15)
 shape([(.12,.62),(-.42,-.12),(-.04,-.1),(-.2,-.8),(.44,.1),(.06,.08),(.3,.62)],.1,mat('blt','#ffd820',.15,coat=1,emit=.8),(.05,-.72,.62),b=.04)
@bit('r/brolly',150,150,3.0,(0,0,1.2),.5)
def _():
 for i in range(10):
  o=lathe([(1.35,1.2),(1.1,1.75),(.6,2.2),(0,2.4)],P('#e8203c' if i%2 else '#ffffff',.15),steps=6);o.modifiers['s'].angle=2*math.pi/10;o.rotation_euler=(0,0,i*2*math.pi/10)
 tube([(0,0,2.5),(0,0,.4),(0,0,.1),(.18,0,-.05),(.36,0,.12)],.07,GO())
# pedestals: tall, the page crops the bottom
def ped(n,f):B['p/'+n]=lambda:shot('p/'+n,f,300,420,4.55,(0,0,-1.35),5.2,36,glass=n=='glass')
def col(m,t=None,r=1.5,cap=None):lathe([(r*.96,-9),(r*.96,-.35)],m,sub=False);lathe([(r*.96,-.45),(r*1.06,-.38),(r*1.08,-.1),(r*1.0,0),(0,0)],cap or m)
def pg():
 col(mat('pgl','#c8f0ff',.02,trans=.85,ior=1.08,coat=1));tor((0,0,-.2),1.6,.07,CH());sph((0,0,-2.4),.7,mat('pc','#38b8f0',.1,emit=.7),(1,1,1.6))
 for i in range(14):bubble((math.sin(i*2.1)*1.0,-.6,-1-.32*i),.08+.05*(i%3))
ped('glass',pg)
def pgr():
 d=noisecol(mat('drt','#7a4a28',.9),'#5a3218','#9a6a3c',3,5,bump=.4);col(d,cap=gm('#4aa810','#c8f850',2));grass(onring(1.55,5200,1),gm('#4aa810','#c8f850',.9),.28,.014,.3)
 for i in range(5):sph((math.sin(i*1.9)*1.2,-1.05,-1.2-.6*i),.2,mat('pb','#b8b0a4',.7),(1.2,.6,.9))
 for x,c in((-.95,'#ffffff'),(1.05,'#ff7ab8')):
  for k in range(6):a=k/6*6.28;sph((x+math.cos(a)*.13,-1.0,.3+math.sin(a)*.13),.1,P(c,.4),(1,.4,1),seg=10)
  sph((x,-1.06,.3),.08,P('#ffb000'),seg=10)
ped('grass',pgr)
def pco():
 m=noisecol(mat('cr','#ff8a7a',.6,sss=.2),'#e84a6a','#ffc0a0',4,3,bump=.6);col(m)
 for i in range(6):a=i/6*6.28+.3;coral((math.cos(a)*1.45,math.sin(a)*1.4,-.15),.75,['#ffb020','#ff5a8a','#c06bff'][i%3],i,5)
 for i in range(5):sph((math.sin(i*2.2)*1.1,-1.2,-1.1-.7*i),.22,mat('prl','#ffffff',.05,coat=1,irid=420))
ped('coral',pco)
def pca():
 m=mat('cnd','#ffffff',.08,coat=1);n=m.node_tree.nodes;l=m.node_tree.links;w=n.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=.55;g=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,.7,0);l.new(g.outputs['Position'],mp.inputs[0]);l.new(mp.outputs[0],w.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';r.color_ramp.elements[0].color=hexc('#ff3a8a');r.color_ramp.elements[1].position=.5;r.color_ramp.elements[1].color=hexc('#ffffff');l.new(w.outputs[0],r.inputs[0]);l.new(r.outputs[0],n['Principled BSDF'].inputs['Base Color']);col(m,cap=P('#ffd0e8',.1))
 for i in range(16):a=i/16*6.28;sph((math.cos(a)*1.55,math.sin(a)*1.55,-.05),.18,P(['#ff5aa8','#ffd84a','#8ae0ff','#b48aff'][i%4],.06),seg=20)
ped('candy',pca)
def pcl():
 m=mat('cloud','#ffffff',1,emit=.36);random.seed(3)
 for i in range(110):a=random.uniform(0,6.28);z=-random.random()**.8*7;sph((math.cos(a)*random.uniform(.6,1.35),math.sin(a)*random.uniform(.6,1.25),z-.45),random.uniform(.32,.55),m,seg=20)
 disc(1.35,.4,m,z=-.05,b=.15);tube([(-1.7+i*.34,-1.5,-2.2+1.0*math.sin(i/10*3.14)) for i in range(11)],.05,P('#ffb020'));tube([(-1.6+i*.32,-1.5,-2.35+.95*math.sin(i/10*3.14)) for i in range(11)],.05,P('#ff5aa8'));tube([(-1.5+i*.3,-1.5,-2.5+.9*math.sin(i/10*3.14)) for i in range(11)],.05,P('#38b8f0'))
ped('cloud',pcl)
def pdi():
 col(mat('dk0','#14141f',.12,coat=1));cs=['#ff2fa0','#38e0ff','#ffd21c','#8aff2a','#a05aff'];random.seed(2)
 for r in range(11):
  for i in range(12):a=i/12*6.283+.26;cube((math.cos(a)*1.45,math.sin(a)*1.45,-.95-r*.66),(.12,.6,.5),mat('ds'+cs[(r*2+i)%5],cs[(r*2+i)%5],.1,emit=1.7 if random.random()<.6 else .25,coat=1),(0,0,a),b=.03)
 tor((0,0,-.22),1.6,.08,mat('nk','#ff2fa0',emit=3))
ped('disco',pdi)
def pma():
 m=noisecol(mat('mar','#f8fafb',.12,coat=1),'#8a98a4','#ffffff',.9,8,.32,.5,distort=2.4);col(m);tor((0,0,-.2),1.62,.06,GO());tor((0,0,-1.1),1.46,.09,GO())
 for i in range(20):a=i/20*6.283;cyl((math.cos(a)*1.46,math.sin(a)*1.46,-5.2),.09,8,m,b=0)
ped('marble',pma)
def pgo():
 world('#7a5a10','#fff4c8','#ffffff',.9,low='#7a3a00');g=GO();col(g)
 for i in range(16):a=i/16*6.283;cyl((math.cos(a)*1.46,math.sin(a)*1.46,-5.4),.13,8,g,b=0)
 for i in range(8):a=i/8*6.283;sph((math.cos(a)*1.6,math.sin(a)*1.6,-.22),.17,P(['#ff2f6a','#22c1f0'][i%2],.03,emit=.35),seg=24)
 shape(star(.5),.16,mat('wst','#ffffff',.1,coat=1),(0,-1.55,-2.1),(math.pi/2,0,0),b=.06)
ped('gold',pgo)
def por():
 w=mat('cw','#f4f5f6',.35,coat=.5);col(w);o=OR();tor((0,0,-.22),1.6,.08,o)
 for i in range(5):cube((-.8+i*.4,-1.36+.12*abs(i-2)**1.6*.5,-.95),(.22,.1,.36),o if i%2==0 else K(),(0,.5,0),b=.01)
 text('01',1.1,o,(0,-1.52,-2.2),(math.pi/2,0,0),depth=.05,font=FB);tor((0,0,-3.4),1.46,.1,o)
ped('dorf',por)
def pze():
 wd=noisecol(mat('wd','#e0b880',.5,coat=.3),'#c08a48','#f0d4a0',1.2,8);col(wd,cap=noisecol(mat('mossy','#6aa82a',.9),'#3f7a14','#a4d844',7,6,bump=.5));random.seed(4);g=gm('#3f8a14','#a4d844',5)
 for i in range(120):a=random.uniform(0,6.28);sph((math.cos(a)*1.52,math.sin(a)*1.52,-.2-random.random()**3*1.2),random.uniform(.12,.2),g,seg=8)
 for z in(-2.6,-4.2):tor((0,0,z),1.46,.07,mat('rope','#8a5a2c',.8))
ped('moss',pze)
# dock and page icons
def ic(n,f,**k):B['u/'+n]=lambda:shot('u/'+n,f,120,120,k.get('o',3.1),(0,0,1.2),k.get('up',5),40,glass=k.get('g',False))
def i_plaza():
 disc(1.35,.3,gm('#4aa810','#c8f850',2),z=.2);tower((-.25,.2,.2),.42,1,2.0);tower((.45,.1,.2),.32,1,1.35);sph((-.85,-.4,.55),.32,gm('#3a9a0c','#b4ee38',2));bubble((.75,-.5,1.9),.42)
def i_shop():
 m=P('#ff4a7a',.1);cube((0,0,1.05),(1.9,1.0,1.7),m,b=.18);tor((0,-.3,1.95),.5,.09,W(),(math.pi/2,0,0),(1,1.15,1));cube((0,-.52,1.05),(1.9,.05,.32),W(),b=.02);shape(star(.42),.1,GO(),(0,-.6,1.05),b=.05)
def i_locker():
 m=gel('sky','#0a62c8','#1e9cf0','#36b6ff','#8fe4ff');ramp(m,[(0,'#0a62c8'),(1,'#8fe4ff')],lo=0,hi=2.6);sph((0,0,1.75),.72,m);lathe([(0,0),(.9,.02),(1.05,.3),(.75,.95),(.35,1.2),(0,1.25)],m);face((0,-.7,1.8),.8,'yay',gap=.36);lathe([(.62,2.15),(.6,2.3),(.3,2.55),(0,2.6)],P('#ff5a3c'));sph((.1,-.7,2.2),.42,P('#d83a20'),(1,.7,.13),rot=(.2,0,0))
def i_board():
 g=GO();world('#7a5a10','#fff4c8','#ffffff',.8,low='#7a3a00');lathe([(0,.2),(.7,.22),(.72,.38),(.3,.5),(.16,.85),(.3,1.15),(.85,1.5),(.98,2.2),(.92,2.25),(.75,1.7),(0,1.35)],g);cube((0,0,.12),(1.3,1.1,.28),K(),b=.05)
 for s in(-1,1):tor((s*.98,0,1.85),.36,.08,g,(math.pi/2,0,0))
 shape(star(.34),.08,W(),(0,-.92,1.85),(math.pi/2-.2,0,0),b=.03)
def i_mod():shape([(0,1.15),(1.0,.8),(.95,-.2),(.55,-.85),(0,-1.2),(-.55,-.85),(-.95,-.2),(-1.0,.8)],.3,P('#2aa84a',.08),(0,0,1.2),b=.14);shape([(-.5,.05),(-.32,.22),(-.08,-.05),(.42,.5),(.6,.32),(-.08,-.42)],.12,W(),(0,-.36,1.2),b=.05)
def i_dev():
 g=CH();
 for i in range(8):a=i/8*6.283;cube((math.cos(a)*.95,0,1.2+math.sin(a)*.95),(.42,.4,.36),g,(0,-a,0),b=.06)
 tor((0,0,1.2),.72,.27,g,(math.pi/2,0,0));sph((0,-.1,1.2),.36,mat('or2','#ff7a10',.1,coat=1,emit=.5),(1,.6,1))
def i_chat():m=P('#ffffff',.08);cube((0,0,1.45),(2.4,.7,1.5),m,b=.34);shape([(-.7,0),(0,.0),(-.75,-.65)],.3,m,(0,0,.85),b=.08);[sph((x,-.38,1.45),.17,P('#1e9cf0'),(1,.5,1)) for x in(-.6,0,.6)]
def i_dew():
 m=gel('dd','#0a62d8','#1ea0f8','#48c4ff','#c8f4ff');ramp(m,[(0,'#0a5ad0'),(.5,'#28b0f8'),(1,'#c8f6ff')],lo=0,hi=2.6);lathe([(0,.1),(.55,.15),(.98,.65),(.98,1.1),(.55,1.8),(.2,2.3),(.01,2.6)],m)
def i_gift():m=P('#ff4a7a',.12);cube((0,0,.8),(1.9,1.7,1.3),m,b=.08);cube((0,0,1.55),(2.1,1.9,.42),m,b=.08);cube((0,0,1.05),(.4,1.95,1.5),GO(),b=.03);[tor((s*.42,-.1,2.0),.32,.11,GO(),(math.pi/2,s*.4,0),(1.2,.8,1)) for s in(-1,1)]
def i_stamp():
 g=GO();world('#7a5a10','#fff4c8','#ffffff',.8,low='#7a3a00');cyl((0,0,1.2),1.25,.3,g,(math.pi/2,0,0),b=.1);tor((0,-.16,1.2),1.0,.06,g,(math.pi/2,0,0));shape(star(.72),.14,W(),(0,-.2,1.2),b=.05)
def i_music():
 m=P('#ff4aa8',.08)
 for x in(-.55,.6):sph((x,0,.55 if x<0 else .75),.42,m,(1.15,.7,.85),rot=(0,-.4,0));cyl((x+.36,0,1.35 if x<0 else 1.5),.08,1.6,m)
 cube((.4,0,2.2),(1.35,.2,.32),m,(0,-.14,0),b=.06)
def i_globe():
 sph((0,0,1.2),1.25,mat('gb','#1a8af0',.06,coat=1));m=gm('#3a9a0c','#b4ee38',2);[sph((x,y,z),r,m,(1,1,1)) for x,y,z,r in((-.4,-.95,1.65,.42),(.5,-.95,1.0,.45),(-.55,-.85,.75,.3),(.75,-.7,1.9,.3))]
for n_,f_ in(('plaza',i_plaza),('shop',i_shop),('locker',i_locker),('board',i_board),('mod',i_mod),('dev',i_dev),('chat',i_chat),('dew',i_dew),('gift',i_gift),('stamp',i_stamp),('music',i_music),('globe',i_globe)):ic(n_,f_,g=n_=='plaza')
@bit('u/bub',160,160,2.7,(0,0,1.2),0,glass=True)
def _():world('#58c0ff','#ffffff','#d8f4ff',1.0,low='#8ae04a');bubble((0,0,1.2),1.25)
@bit('u/cloud',420,220,5.6,(0,0,1.1),.2)
def _():cloud((0,0,.55),1.05,5)
@bit('u/ship',150,220,3.6,(0,0,1.2),.3)
def _():hotair((0,0,1.55),1.15)
@bit('u/plane',150,100,2.9,(0,0,1.2),1.5)
def _():
 m=mat('pp','#ffffff',.4);n=mat('pp2','#c4dcec',.4);mesh([(-1.3,0,1.2),(1.1,-.9,1.35),(1.1,.0,1.3),(1.1,0,.85),(1.1,.9,1.35)],[(0,1,2),(0,2,4)],m,smooth=False);mesh([(-1.3,0,1.2),(1.1,0,1.3),(1.1,0,.85)],[(0,1,2)],n,smooth=False)
@bit('u/petal',48,48,2.6,(0,0,1.2),1)
def _():sph((0,0,1.2),1.0,P('#ff9ac8',.4,sss=.4),(1,.3,.62),rot=(.5,.5,0))
@bit('u/maple',56,56,2.8,(0,0,1.2),0)
def _():shape([(math.sin(a)*r,math.cos(a)*r) for a,r in((0,1.25),(.35,.62),(.85,1.15),(1.2,.6),(1.9,.95),(2.5,.42),(3.14,.5),(3.78,.42),(4.38,.95),(5.08,.6),(5.43,1.15),(5.93,.62))],.05,noisecol(mat('mp','#f0502a',.4,sss=.3),'#e8301a','#ff9a3a',2,3),(0,0,1.2),(math.pi/2-.4,.4,0),b=.05)
@bit('u/seed',56,56,2.8,(0,0,1.2),0)
def _():
 f=mat('fl2','#ffffff',.6,emit=.6)
 for i in range(15):a=-1.2+i*.17;tube([(0,0,.6),(math.sin(a)*1.1,0,.9+math.cos(a)*1.1)],.03,f)
 tube([(0,0,.6),(.05,0,-.05)],.04,f);sph((.05,0,-.05),.12,P('#a8783a'),(.7,.7,1.6))
if __name__=='__main__':
 for d in 'cmkrpu':os.makedirs('raw/'+d,exist_ok=True);os.makedirs('out/'+d,exist_ok=True)
 a=sys.argv[1:]
 for n in B:
  if a and not any(n.startswith(x) for x in a):continue
  try:B[n]()
  except Exception as e:
   import traceback;print('FAIL',n,e);traceback.print_exc()

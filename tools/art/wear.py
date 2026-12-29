from buddy import *
W=lambda:mat('white','#f6fafc',.2,coat=1)
K=lambda:mat('black','#14181c',.22,coat=1)
OR=lambda:mat('or','#ff6a10',.22,coat=1)
GO=lambda:mat('gold','#ffb81c',.12,metal=1)
CH=lambda:mat('chr','#e8f0f4',.08,metal=1)
GL=lambda c='#e8faff':mat('gl'+c,c,.02,trans=1,ior=1.12,coat=1)
P=lambda c,r=.22,**k:mat('p'+c,c,r,coat=1,**k)
T=HZ+HR*.95 # crown of the head
def star(r=.3,q=.45,n=5):return[(math.sin(i*math.pi/n)*(r if i%2==0 else r*q),math.cos(i*math.pi/n)*(r if i%2==0 else r*q)) for i in range(2*n)]
H={}
def swim(m,c,rx,ry,s,off=0):
 a=ph()+off;x,y=c[0]+math.cos(a)*rx,c[1]+math.sin(a)*ry;h=math.atan2(math.cos(a)*ry,-math.sin(a)*rx);o=sph((x,y,c[2]),s,m,(1.4,.55,.95),rot=(0,0,h),seg=24);w=.5*math.sin(a*5);t=shape([(0,0),(-1.1*s,.85*s),(-.85*s,0),(-1.1*s,-.85*s)],.03,m,(x-math.cos(h)*s*1.1,y-math.sin(h)*s*1.1,c[2]),b=.02);t.rotation_euler=(math.pi/2,0,h+w)
def hat(f):H['h-'+f.__name__[2:]]=f;return f
def prop(f):H['p-'+f.__name__[2:]]=f;return f
def leaf(p,l,w,rot,m):
 pts=[(0,0),(w*.5,l*.25),(w*.55,l*.55),(0,l),(-w*.55,l*.55),(-w*.5,l*.25)];o=shape(pts,.03,m,p,rot,b=.03,bez=True);return o
@hat
def h_sprout():
 tube([(0,0,T-.1),(.02,0,T+.2),(-.03,0,T+.5)],.06,P('#4f9a14'));m=P('#7ed321');n=P('#a8ec4a');o=sph((.42,-.05,T+.72),.42,m,(1,.35,.45),rot=(0,-.5,0));o=sph((-.4,-.05,T+.66),.36,n,(1,.35,.45),rot=(0,.55,0));sph((0,0,T+.46),.09,m)
@hat
def h_cap():
 r=P('#f0342c');lathe([(1.34,HZ+.38),(1.36,HZ+.62),(1.2,HZ+1.1),(.75,HZ+1.42),(0,HZ+1.5)],r);sph((0,0,HZ+1.5),.12,P('#fff4e8'));o=sph((.35,-1.25,HZ+.5),1,P('#c81e18'),(.95,.75,.09),rot=(.18,0,.15));shape(star(.34),.05,W(),(0,-1.23,HZ+.86),(math.pi/2-.35,0,0),b=.02)
@hat
def h_snorkel():
 a=P('#ff8a10');tor((0,-1.0,HZ+.12),.92,.13,a,(math.pi/2,0,0),(1.12,.62,1));sph((0,-1.02,HZ+.12),.9,mat('sg','#8fe8ff',.03,trans=.95,ior=1.05,coat=1),(1.1,.12,.6));tube([(1.15,-.3,HZ-.55),(1.5,-.2,HZ-.3),(1.52,0,HZ+.8),(1.5,0,HZ+1.9)],.13,a);cyl((1.5,0,HZ+1.9),.17,.4,P('#ffe030'));tor((0,0,HZ+.12),1.3,.07,K(),sc=(1,1,1.6))
@hat
def h_phones():
 w=W();tor((0,0,HZ+.05),1.42,.1,w,(math.pi/2,0,0),(1,1,1))
 for s in(-1,1):cyl((s*1.32,-.02,HZ),.5,.28,w,(0,math.pi/2,0),b=.09);cyl((s*1.49,-.02,HZ),.34,.08,CH(),(0,math.pi/2,0));tor((s*1.2,-.02,HZ),.4,.13,P('#22c1f0'),(0,math.pi/2,0))
@hat
def h_propeller():
 cs=['#ffca20','#1e9cf0','#ff4a3c','#5ac81a']
 for i in range(8):
  me=lathe([(1.34,HZ+.42),(1.32,HZ+.75),(1.05,HZ+1.15),(.55,HZ+1.42),(0,HZ+1.48)],P(cs[i%4]),steps=12);me.modifiers['s'].angle=math.pi/4;me.rotation_euler=(0,0,i*math.pi/4)
 tor((0,0,HZ+.42),1.34,.07,W());cyl((0,0,HZ+1.62),.07,.4,CH());sph((0,0,HZ+1.84),.12,P('#ff4a3c'))
 for s in(-1,1):sph((s*.62*math.cos(ph()),s*.62*math.sin(ph()),HZ+1.84),.6,P('#ff4a3c' if s>0 else '#ffca20'),(1,.24,.07),rot=(s*.35,0,ph()))
@hat
def h_frog():
 g=P('#58c41c',sss=.2);o=lathe([(1.0,HZ-1.0),(1.32,HZ-.6),(1.46,HZ+.1),(1.34,HZ+.8),(.85,HZ+1.3),(0,HZ+1.46)],g);c=sph((0,-1.55,HZ-.02),1.12,None,(1.02,.95,.92));c.hide_render=True;b=o.modifiers.new('c','BOOLEAN');b.object=c;b.operation='DIFFERENCE'
 for s in(-1,1):sph((s*.66,-.35,HZ+1.36),.42,g);sph((s*.68,-.62,HZ+1.42),.27,W());sph((s*.68,-.84,HZ+1.44),.13,K());sph((s*.98,-1.0,HZ-.52),.14,P('#ff9ab0'),(1,.4,.7))
@hat
def h_party():
 m=P('#ff4a9c');lathe([(.72,T-.22),(.02,T+1.32)],m,sub=False)
 for i,c in enumerate(['#ffe030','#38d0f0','#ffffff']):z=T+.02+i*.36;tor((0,0,z),.72*(1-(z-T+.22)/1.54)+.015,.055,P(c))
 for a in range(9):sph((math.cos(a*.7)*.16,math.sin(a*.7)*.16,T+1.36+math.sin(a*2)*.1),.12,P('#ffe030',.5),seg=12)
@hat
def h_bucket():
 m=P('#3f86e0',.55);n=mat('bk2','#ffffff',.6);lathe([(1.72,HZ+.28),(1.66,HZ+.34),(1.28,HZ+.72),(1.2,HZ+1.3),(1.02,HZ+1.44),(0,HZ+1.46)],m);tor((0,0,HZ+.8),1.27,.05,n)
 for a in range(7):t=a*.9-2.8;sph((math.cos(t)*1.25,math.sin(t)*1.25,HZ+1.1),.12,P('#ffe030'),seg=12)
@hat
def h_chef():
 m=mat('cf','#ffffff',.5,sss=.2);lathe([(1.02,HZ+.75),(1.04,HZ+1.35),(1.0,HZ+1.4)],m);mb([(0,0,T+.75,.95),(-.6,0,T+.6,.75),(.6,0,T+.6,.75),(0,-.5,T+.65,.75),(-.3,-.3,T+1.0,.6),(.4,-.2,T+.95,.6)],m)
@hat
def h_cowboy():
 m=P('#b8702c',.5);d=P('#6a3510',.4);o=lathe([(2.0,T-.28),(1.95,T-.22),(1.1,T-.3),(.98,T-.15),(.9,T+.55),(.6,T+.82),(0,T+.72)],m);w=o.modifiers.new('w','SIMPLE_DEFORM');o2=tor((0,0,T-.12),.99,.09,d,sc=(1,1,1.5));cube((0,-1.05,T-.1),(.3,.08,.24),GO(),b=.03);o.modifiers.remove(w)
 bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.ops.object.convert(target='MESH')
 for v in o.data.vertices:
  r=math.hypot(v.co.x,v.co.y)
  if r>1.0:v.co.z+=(abs(v.co.x)/1.95)**2.4*.75*((r-1.0)/.95)
@hat
def h_tophat():
 k=mat('tk','#16202c',.18,coat=1);lathe([(1.45,T-.2),(1.45,T-.12),(.98,T-.14),(.92,T+.3),(1.0,T+1.12),(1.0,T+1.2),(0,T+1.18)],k);tor((0,0,T+.05),.96,.1,P('#e8242c'),sc=(1,1,1.8));shape(star(.2),.05,GO(),(.55,-.86,T+.08),(math.pi/2,0,.55),b=.02)
@hat
def h_headset():
 g=CH()
 for s in(-1,1):
  tube([(s*.35,0,T-.1),(s*.45,0,T+.3),(s*.85,0,T+.62)],.055,g);sph((s*.95,0,T+.76),.24,mat('an','#fff04a',.2,emit=1.6,emitcol='#ffe020'))
  tor((s*.35,0,T),.12,.05,g)
@hat
def h_wizard():
 m=mat('wz','#5a34d0',.35,coat=.6);noisecol(m,'#3a1a9c','#7a4af0',1.4,2);o=lathe([(1.95,T-.3),(1.9,T-.24),(1.05,T-.2),(.72,T+.35),(.4,T+.95),(.02,T+1.5)],m);tor((0,0,T-.08),1.0,.1,GO(),sc=(1,1,1.3));s=mat('ws','#fff0a0',.2,emit=.7,emitcol='#ffd840')
 for x,z,r,q in((-.35,T+.3,.17,.3),(.32,T+.62,.13,-.2),(-.05,T+1.0,.09,.1),(.5,T+.18,.1,.4)):shape(star(r),.04,s,(x,-.86+.42*(z-T),z),(math.pi/2-.35,0,q),b=.01)
@hat
def h_halo():
 tor((0,0,T+.55),.85,.13,mat('hl','#fff2a8',.15,emit=1.5,emitcol='#ffd648'),(.32,0,0));tor((0,0,T+.55),.85,.2,mat('hg','#fff6c8',1,alpha=.16,emit=.8,emitcol='#ffe88a'),(.32,0,0))
@hat
def h_crown():
 g=GO();n=8;R=.98;v=[];f=[];z0=T-.3
 for i in range(n*8):a=i/(n*8)*2*math.pi+PH[0]*math.pi/2;t=abs((i%8)/8*2-1);h=.42+.62*t**1.4;v+=[(math.cos(a)*R,math.sin(a)*R,z0),(math.cos(a)*R*1.12,math.sin(a)*R*1.12,z0+h)]
 N=n*8
 for i in range(N):j=(i+1)%N;f.append((2*i,2*j,2*j+1,2*i+1))
 me=bpy.data.meshes.new('c');me.from_pydata(v,[],f);o=bpy.data.objects.new('c',me);bpy.context.collection.objects.link(o);o.modifiers.new('s','SOLIDIFY').thickness=.09;bev(o,.02,2);fin(o,g,False);tor((0,0,z0+.06),R+.02,.1,g)
 for i in range(n):a=i/n*2*math.pi+PH[0]*math.pi/2;sph((math.cos(a)*1.13,math.sin(a)*1.13,z0+1.1),.13,g);b=a+math.pi/n;sph((math.cos(b)*1.06,math.sin(b)*1.06,z0+.28),.13,P(['#ff2f6a','#22c1f0'][i%2],.05,emit=.3),(1,1,1.2))
@hat
def h_bowl():
 lathe([(1.02,HZ-1.12),(1.45,HZ-.75),(1.68,HZ+.05),(1.5,HZ+.85),(1.05,HZ+1.32),(1.0,HZ+1.4)],GL('#d8f8ff'));tor((0,0,HZ+1.42),1.0,.08,GL('#a8ecff'));tor((0,0,HZ-1.1),1.08,.12,CH());swim(P('#ff8a1e',.2,emit=.25),(0,0,HZ+1.0+.12*math.sin(ph()*2)),1.12,.9,.27);P2=P('#4fc81a')
 for x in(-.85,-.65):tube([(x,.4,HZ-.9),(x-.12,.4,HZ-.4),(x+.1,.4,HZ),(x-.05,.4,HZ+.45)],.07,P2)
@hat
def h_disc():
 m=mat('cd','#f4f6ff',.12,metal=1,irid=600);n=m.node_tree.nodes;l=m.node_tree.links;g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');a=n.new('ShaderNodeMath');a.operation='ARCTAN2';l.new(g.outputs['Position'],s.inputs[0])
 sb=n.new('ShaderNodeMath');sb.operation='SUBTRACT';sb.inputs[1].default_value=HZ+.75;OFF=n.new('ShaderNodeMath');OFF.inputs[1].default_value=PH[0];l.new(s.outputs['Z'],sb.inputs[0]);l.new(sb.outputs[0],a.inputs[0]);l.new(s.outputs['X'],a.inputs[1]);mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=2/(2*math.pi);l.new(a.outputs[0],mu.inputs[0]);fr=n.new('ShaderNodeMath');fr.operation='FRACT';l.new(mu.outputs[0],OFF.inputs[0]);l.new(OFF.outputs[0],fr.inputs[0]);h=n.new('ShaderNodeCombineColor');h.mode='HSV';h.inputs[1].default_value=.55;h.inputs[2].default_value=1;l.new(fr.outputs[0],h.inputs[0]);l.new(h.outputs[0],n['Principled BSDF'].inputs['Base Color'])
 o=lathe([(.32,0),(1.95,0),(1.95,.05),(.32,.05),(.32,0)],m,sub=False);o.location=(0,.7,HZ+.75);o.rotation_euler=(math.pi/2,0,0)
@hat
def h_cone():
 o=OR();lathe([(1.0,T-.16),(.95,T-.12),(.62,T-.08),(.16,T+1.4),(.0,T+1.42)],o);w=W()
 for z,r in((T+.35,.5),(T+.82,.345)):
  c=cyl((0,0,z),r+.055,.24,w,r2=r-.03,b=.01)
 cube((0,0,T-.2),(1.9,1.9,.12),K(),b=.05)
@hat
def h_duck():
 y=P('#ffd21c',.15,sss=.2);b=P('#ff7a10');sph((0,0,T+.18),.72,y,(1.2,1,.72));sph((-.35,-.1,T+.9),.44,y);sph((-.78,-.15,T+.86),.2,b,(1.2,1,.5));sph((-.5,-.47,T+1.02),.075,K());sph((.75,0,T+.42),.28,y,(1,.7,1.1),rot=(0,.7,0))
@hat
def h_bulb():
 lathe([(.3,T+.02),(.34,T+.25),(.72,T+.72),(.7,T+1.12),(.36,T+1.4),(0,T+1.46)],GL('#fffbe0'));cyl((0,0,T-.02),.36,.3,CH());tor((0,0,T-.02),.36,.05,CH());tube([(-.1,0,T+.1),(-.24,0,T+.7),(-.1,0,T+.95),(0,0,T+.72),(.1,0,T+.95),(.24,0,T+.7),(.1,0,T+.1)],.045,mat('fi','#ffe878',.2,emit=6,emitcol='#ffc020'))
@hat
def h_bonsai():
 lathe([(.42,T-.05),(.62,T+.02),(.68,T+.24),(.6,T+.26)],P('#e8e4dc',.3));sph((0,0,T+.22),.58,mat('dirt','#5a3a22',.9),(1,1,.25));tube([(0,0,T+.2),(.18,0,T+.45),(-.1,0,T+.7),(.1,0,T+.95)],.09,mat('bark','#7a4a28',.7),radii=[1.3,1,.8,.5]);g=mat('bl','#4a9a28',.6,sss=.2);noisecol(g,'#2f7a14','#8ad03a',9,3)
 random.seed(3)
 for c in((-.42,0,T+.78),(.46,0,T+.72),(.05,-.05,T+1.14)):
  for i in range(16):sph((c[0]+random.uniform(-.32,.32),c[1]+random.uniform(-.22,.22),c[2]+random.uniform(-.08,.13)),random.uniform(.1,.17),g,seg=12)
# ---------- things to carry ----------
HR_=(1.87,-.45,1.1)
@prop
def p_balloon():
 tube([(1.87,-.4,1.1),(2.05,-.3,2.6),(1.9,-.2,3.9),(2.05,-.2,4.6)],.022,W());m=P('#ff3a6a',.05,sss=.3);sph((2.1,-.2,5.4),.72,m,(1,1,1.18));cyl((2.08,-.2,4.55),.1,.12,m,r2=.03)
@prop
def p_scarf():
 m=mat('sc','#f03a30',.75);w=mat('sw','#ffffff',.8);tor((0,-.02,2.42),.78,.25,m,sc=(1.05,1,.9))
 o=cube((.55,-1.2,1.7),(.52,.17,1.3),m,(.1,-.12,0),b=.07)
 for i in range(3):cube((.55+(i-1)*-.045,-1.31,1.3+i*.36),(.55,.06,.13),w,(.1,-.12,0),b=.02)
 for i in range(5):tube([(.36+i*.11,-1.25,1.2),(.33+i*.12,-1.27,.98)],.035,m)
@prop
def p_fishbowl():
 lathe([(.3,.62),(.62,.72),(.88,1.25),(.72,1.75),(.6,1.86)],GL('#e0faff')).location=(0,-1.6,0);tor((0,-1.6,1.88),.6,.06,GL('#a8ecff'));w=mat('bw','#38bdf0',.03,trans=.75,ior=1.1,coat=1);lathe([(0,.7),(.58,.76),(.82,1.25),(.76,1.5),(0,1.5)],w).location=(0,-1.6,0)
 swim(P('#ff7a1e',.2,emit=.4),(0,-1.6,1.18+.08*math.sin(ph()*2)),.42,.3,.21)
 for s in(-1,1):tube([(s*1.75,-.4,1.2),(s*1.2,-1.1,1.0),(s*.8,-1.5,1.05)],.02,GL())
@prop
def p_mug():
 m=W();p=(1.9,-.75,1.3);lathe([(0,0),(.36,0),(.4,.06),(.42,.78),(.36,.8),(.34,.72),(.33,.1),(0,.08)],m,p=p);tor((2.36,-.75,1.7),.2,.065,m,(math.pi/2,0,0));cyl((1.9,-.75,1.98),.34,.02,mat('co','#4a2410',.1,coat=1),b=0);shape([(0,-.13),(.15,.04),(.08,.13),(0,.07),(-.08,.13),(-.15,.04)],.03,P('#ff3a5c'),(1.88,-1.19,1.68),b=.02)
 for i in(-1,1):tube([(1.9+i*.12,-.75,2.15),(1.82+i*.12,-.75,2.4),(1.98+i*.12,-.75,2.65),(1.9+i*.12,-.75,2.95)],.05,mat('stm','#ffffff',1,alpha=.45,emit=.5),radii=[1,1.3,1,.1])
@prop
def p_flower():
 tube([(1.87,-.45,1.0),(2.0,-.4,2.0),(1.85,-.4,3.0)],.055,P('#3f9a14'));m=P('#ff7ab8',.35,sss=.3);c=(1.85,-.5,3.3)
 for i in range(12):a=i/12*2*math.pi;sph((c[0]+math.cos(a)*.42,c[1]+(.03 if i%2 else 0),c[2]+math.sin(a)*.42),.34,m,(1,.22,.36),rot=(0,-a,0))
 sph((c[0],c[1]-.08,c[2]),.22,P('#ffd21c',.6),(1,.5,1));sph((2.15,-.4,2.0),.3,P('#5ab81a'),(1,.25,.4),rot=(0,-.6,0))
@prop
def p_skate():
 o=cube((0,-.25,-.02),(3.9,1.15,.13),P('#ff3a7a'),b=.06);
 for s in(-1,1):cube((s*2.08,-.25,.1),(.55,1.1,.13),P('#ff3a7a'),(0,-s*.45,0),b=.06)
 cube((0,-.82,-.02),(3.8,.03,.05),P('#ffe030'),b=0)
 for x in(-1.25,1.25):
  for y in(-.75,.3):cyl((x,y,-.2),.2,.22,P('#38d0f0'),(math.pi/2,0,0),b=.05);cyl((x,y-.12,-.2),.08,.04,CH(),(math.pi/2,0,0),b=0)
@prop
def p_guitar():
 bpy.ops.object.empty_add(location=(0,0,0));m=P('#ff6a14',.12);b=mat('gn','#5a2a0c',.35,coat=.6);o=[shape([(-.95,.1),(-1.0,.55),(-.5,.72),(-.1,.45),(.3,.55),(.6,.3),(.62,-.3),(.3,-.55),(-.1,-.45),(-.5,-.72),(-1.0,-.55),(-.95,-.1)],.2,m,b=.06,bez=True)]
 o+=[cube((1.45,-.1,0),(1.9,.12,.2),b,b=.03),cube((2.55,-.1,0),(.42,.14,.34),b,b=.04),cyl((.05,-.2,0),.24,.05,K(),(math.pi/2,0,0),b=.01),cube((-.55,-.2,0),(.12,.08,.5),b,b=.02)]
 for i in range(4):o.append(tube([(-.55,-.26,-.08+i*.053),(2.4,-.2,-.06+i*.04)],.01,CH()))
 for s in(-1,1):
  for x in(2.45,2.65):o.append(sph((x,-.1,s*.24),.06,CH(),seg=12))
 e=bpy.context.scene.objects[[x.name for x in bpy.context.scene.objects if x.type=='EMPTY'][0]]
 for x in o:x.parent=e
 e.location=(-.25,-1.72,1.25);e.rotation_euler=(0,-.5,0);e.scale=(.95,)*3
@prop
def p_boombox():
 m=P('#38424c',.25);cube((0,-1.75,1.15),(2.3,.6,1.2),m,b=.12);tor((0,-1.75,1.75),.7,.07,CH(),(math.pi/2,0,0),(1,.45,1))
 for s in(-1,1):cyl((s*.68,-2.07,1.08),.4,.08,CH(),(math.pi/2,0,0));cyl((s*.68,-2.12,1.08),.32,.06,K(),(math.pi/2,0,0));sph((s*.68,-2.12-.1*max(0,math.sin(ph()*2)),1.08),.15+.05*max(0,math.sin(ph()*2)),P('#ff6a10'),(1,.5,1))
 cube((0,-2.06,1.42),(.62,.05,.3),K(),b=.01);[cube((-.22+i*.11,-2.09,1.3+.12*abs(math.sin(ph()+i*1.3))),(.08,.04,.04+.24*abs(math.sin(ph()+i*1.3))),mat('scr','#8affc8',.1,emit=1.6,emitcol='#40ffb0'),b=0) for i in range(5)]
 for i in range(3):cube((-.17+i*.17,-2.08,1.0),(.1,.06,.1),P(['#ffd21c','#22c1f0','#ff3a6a'][i]),b=.02)
@prop
def p_wings():
 m=mat('wg','#ff8ad8',.15,trans=.35,ior=1.1,coat=1,emit=.2,irid=480);ramp(m,[(0,'#5a4af0'),(.5,'#ff6ad0'),(1,'#ffd0f0')],lo=.6,hi=4.4);F=.05+.5*(.5+.5*math.sin(ph()))
 for s in(-1,1):
  bpy.ops.object.empty_add(location=(s*.35,.75,1.9));e=bpy.context.object
  o=[shape([(s*x,y) for x,y in((0,0),(.6,1.3),(1.7,2.3),(2.6,2.1),(2.5,.9),(1.4,-.1))],.03,m,(0,0,.1),b=.035,bez=True),shape([(s*x,y) for x,y in((0,0),(1.3,.1),(2.35,-.3),(2.05,-1.4),(1.0,-1.35))],.03,m,(0,-.05,0),b=.035,bez=True),sph((s*1.75,-.1,1.55),.2,P('#38e0ff',emit=.4),(1,.3,1)),sph((s*1.6,-.1,-.6),.15,P('#ffe030',emit=.4),(1,.3,1))]
  for x in o:x.parent=e
  e.rotation_euler=(0,0,-s*F)
@prop
def p_cape():
 m=mat('cp','#e01e28',.4,coat=.4,sss=.1);v=[];f=[];N=28;M=12
 for j in range(M+1):
  t=j/M;w=.8+1.75*t**.7
  for i in range(N+1):u=i/N*2-1;v.append((u*w,.75+.35*t+math.sin(u*9-ph())*.1*t,2.3-2.25*t-(.12*math.cos(u*9-ph())*t)))
 for j in range(M):
  for i in range(N):a=j*(N+1)+i;f.append((a,a+1,a+N+2,a+N+1))
 me=bpy.data.meshes.new('c');me.from_pydata(v,[],f);o=bpy.data.objects.new('c',me);bpy.context.collection.objects.link(o);o.modifiers.new('s','SOLIDIFY').thickness=.05;o.modifiers.new('u','SUBSURF').render_levels=2;fin(o,m);tor((0,0,2.3),.62,.1,GO())
@prop
def p_jetpack():
 c=W();o=OR()
 for s in(-1,1):
  lathe([(0,0),(.36,.05),(.42,.5),(.42,1.5),(.3,1.9),(0,2.1)],c,p=(s*1.75,.95,1.1));tor((s*1.75,.95,2.2),.42,.07,o);tor((s*1.75,.95,3.0),.42,.07,o);cyl((s*1.75,.95,.95),.34,.34,K(),r2=.2)
  J=.75+.35*abs(math.sin(ph()*2+s));lathe([(0,-1.05*J),(.12,-.7*J),(.27,-.2),(.24,0)],mat('fl','#ffb020',.4,emit=5,emitcol='#ff8a10'),p=(s*1.75,.95,.75));lathe([(0,-.65*J),(.1,-.3*J),(.13,0)],mat('fl2','#ffffff',.4,emit=9,emitcol='#fff0b0'),p=(s*1.75,.75,.75))
@prop
def p_player():
 w=W();cube((1.95,-.78,1.45),(.66,.16,1.08),w,(0,.12,0),b=.09);cube((1.98,-.875,1.72),(.5,.03,.36),mat('ps','#5ad0ff',.1,emit=1.1,emitcol='#40b8ff'),(0,.12,0),b=.01);cyl((1.92,-.875,1.2),.2,.04,P('#c8d4dc'),(math.pi/2,0,0));cyl((1.92,-.9,1.2),.07,.03,w,(math.pi/2,0,0))
 for s in(-1,1):tube([(1.98,-.7,1.95),(1.5,-1.25,2.3),(s*.5,-1.2,2.35),(s*1.0,-1.05,2.8),(s*1.32,-.25,HZ-.3)],.028,w);sph((s*1.3,-.22,HZ-.1),.14,w)
@prop
def p_pinwheel():
 tube([(1.87,-.45,.8),(1.95,-.45,3.2)],.05,W());c=(1.95,-.62,3.3);cs=['#ff4a3c','#ffca20','#38c8f0','#6ad01c']
 for i in range(8):a=i*math.pi/4+ph()/2;shape([(0,0),(.95,.05),(.6,.42),(.28,.3)],.03,P(cs[i%4]),c,(math.pi/2,a,0),b=.02)
 sph((c[0],c[1]-.1,c[2]),.11,GO())
@prop
def p_lantern():
 tube([(1.87,-.45,1.1),(2.1,-.5,1.5),(2.1,-.5,1.85)],.045,K());lathe([(.18,0),(.46,.16),(.56,.62),(.46,1.08),(.18,1.24)],mat('ln','#ff5a2a',.5,emit=1.9,emitcol='#ff6a20'),p=(2.1,-.62,.42))
 for z in(.4,1.68):cyl((2.1,-.62,z),.22,.1,GO())
 for i in range(5):tor((2.1,-.62,.62+i*.21),[.44,.54,.56,.54,.44][i],.018,P('#ffd070'))
@prop
def p_plane():
 m=mat('pp','#ffffff',.4);o=shape([(0,0),(1.5,.0),(0,.75)],.02,m,(-2.6,-.9,4.0),(1.25,.25,.15),b=.012);shape([(0,0),(1.5,.0),(0,-.6)],.02,mat('pp2','#d4e6f2',.4),(-2.6,-.9,4.0),(2.1,.2,.15),b=.012)
 for i in range(6):sph((-2.6+.12*i,-.6,3.6-.32*i),.05,mat('dt','#ffffff',.5,alpha=.8,emit=.4),seg=10)
@prop
def p_koi():
 w=P('#fff6ee',.15,sss=.2);o=P('#ff5a14',.15);z=3.0+.14*math.sin(ph());t=.35*math.sin(ph()*2);sph((-1.75,-.7,z),.55,w,(1.25,.62,.72));sph((-2.02,-.92,z+.14),.3,o,(1.2,.55,.75));sph((-1.45,-.95,z+.16),.26,o,(1.2,.5,.7));shape([(0,0),(.62*math.cos(t),.42),(.46*math.cos(t),0),(.6*math.cos(t),-.38)],.03,o,(-1.18,-.7,z),b=.025,bez=True,rot=(math.pi/2,0,t));shape([(0,0),(.3,.36),(.55,.05)],.03,w,(-1.95,-.72,z+.32),b=.02);sph((-2.25,-1.02,z+.1),.06,K(),seg=14)
 for i,(x,r) in enumerate(((-2.5,.1),(-2.35,.15),(-2.6,.08))):q=(PH[0]+i/3)%1;sph((x,-.6,z+.35+q*1.3),r*(.4+q),GL())
@prop
def p_dolphin():
 m=mat('dol','#7ad8ff',.05,coat=1,sss=.2,irid=300);a=PH[0]*2*math.pi;ramp(m,[(0,'#dff6ff'),(.45,'#38b0f0'),(1,'#0a5ac8')],axis='Z',lo=2.2,hi=4.6);cx,cz,R=1.0,3.2,1.25;pt=[]
 for i in range(9):b=-a+.95-i*.21;pt.append((cx+math.cos(b)*R,-1.1,cz+math.sin(b)*R))
 tube(pt[::-1],.36,m,radii=[.12,.35,.62,.85,1,1.02,.9,.62,.2]);h=pt[0];h2=pt[1];d=math.atan2(h[2]-h2[2],h[0]-h2[0]);sph((h[0]+math.cos(d)*.12,-1.1,h[2]+math.sin(d)*.12),.13,m,(1.9,.8,.6),rot=(0,-d,0))
 q=pt[4];r=math.atan2(q[2]-cz,q[0]-cx);shape([(0,0),(-.28,.52),(.34,.08)],.05,m,(q[0]+math.cos(r)*.22,-1.1,q[2]+math.sin(r)*.22),(math.pi/2,-(r-math.pi/2),0),b=.03,bez=True)
 q=pt[-1];r=math.atan2(q[2]-cz,q[0]-cx)-math.pi/2;tube([(q[0]-math.cos(r)*0,-1.45,q[2]),(q[0]+math.cos(r)*.22,-1.1,q[2]+math.sin(r)*.22),(q[0],-.75,q[2])],.1,m,radii=[.4,1.3,.4])
 for i in range(5):b=-a-1.1-i*.35;sph((cx+math.cos(b)*(R+.1*math.sin(i*3)),-1.0,cz+math.sin(b)*R),.1-.014*i,GL('#c8f4ff'),seg=20)
@prop
def p_jelly():
 bpy.context.scene.cycles.film_transparent_glass=True;q=.5+.5*math.sin(ph());x,y,z=1.95,-.7,3.6+.18*math.sin(ph()-1);w=1+.14*q;j=mat('pj','#ff8ae8',.06,trans=.5,ior=1.12,coat=1,emit=.55,emitcol='#ff5ad8');ramp(j,[(0,'#58f0ff'),(.5,'#b07aff'),(1,'#ff9ae8')],lo=z-.1,hi=z+.9);lathe([(.56*w,-.05),(.66*w,0),(.62*w,.32),(.42*w,.66),(.18*w,.8),(0,.82)],j,p=(x,y,z));tor((x,y,z-.02),.62*w,.05,mat('pjr','#a8ffff',.2,emit=3,emitcol='#58f4ff'))
 for i in range(6):a=i/6*2*math.pi;r=.38;tube([(x+math.cos(a)*r,y+math.sin(a)*r,z),(x+math.cos(a)*r+.12*math.sin(ph()+i),y,z-.5),(x+math.cos(a)*r*.8+.16*math.sin(ph()+i+1.5),y,z-1.0),(x+math.cos(a)*r*.6+.2*math.sin(ph()+i+3),y,z-1.5)],.05,mat('pjt'+str(i%2),['#ff9aec','#8ae8ff'][i%2],.1,coat=1,emit=.6),radii=[1.2,1,.7,.3])
@hat
def h_turbine():
 w=W();lathe([(.55,T-.14),(.5,T-.02),(.12,T+.06),(.075,T+.9),(0,T+.92)],w);sph((0,-.05,T+1.0),.15,w)
 for i in range(3):a=ph()/3+i*2*math.pi/3+math.pi/2;shape([(0,-.05),(.3,-.13),(.8,-.09),(1.12,0),(.5,.07),(0,.05)],.03,w,(0,-.2,T+1.0),(math.pi/2,-a,0),b=.025,bez=True)
 sph((0,-.24,T+1.0),.1,P('#7ed321'))
@hat
def h_ufo():
 bpy.context.scene.cycles.film_transparent_glass=True;z=T+.75+.08*math.sin(ph());c=CH();lathe([(0,-.18),(.55,-.16),(1.25,0),(1.28,.05),(.6,.2),(0,.22)],c,p=(0,0,z));sph((0,0,z+.2),.5,GL('#a8f8ff'),(1,1,.85));sph((0,0,z+.24),.2,mat('ug','#7ed321',.2,coat=1,emit=.4))
 for i in range(10):
  a=i/10*2*math.pi;on=(i-round(PH[0]*20))%5==0;sph((math.cos(a)*1.0,math.sin(a)*1.0,z+.02),.1,mat('ul'+str(on),'#fff6a0' if on else '#38b0f0',.2,emit=5 if on else .5,emitcol='#ffe040' if on else '#1890e8'),seg=16)
 lathe([(.95,-.72),(.35,-.16)],mat('ub','#d8fff0',1,alpha=.22,emit=.9,emitcol='#a8ffd8'),p=(0,0,z),sub=False)
@hat
def h_cloud():
 z=T+.72+.06*math.sin(ph());m=mat('cl','#ffffff',.5,sss=.3);mb([(0,0,z,.62),(-.55,0,z-.08,.5),(.58,0,z-.06,.52),(-.22,-.1,z+.28,.5),(.3,-.05,z+.24,.46)],m,.06);d=mat('dr','#38b8ff',.04,coat=1,emit=.25)
 for i in range(7):q=(PH[0]+i*.37)%1;x=-.75+i*.25;g=HZ+math.sqrt(max(.1,HR**2-x*x))*.9;sph((x,-.6,z-.35-q*(z-.35-g+.2)),.07,d,(1,1,1.6),seg=16)
@hat
def h_planet():
 z=T+.85;m=mat('pl','#ffb060',.15,coat=1,sss=.2);ramp(m,[(0,'#e8508a'),(.3,'#ff9a50'),(.5,'#ffe0a0'),(.7,'#ff8a5a'),(1,'#c84ab8')],lo=z-.55,hi=z+.55);sph((0,0,z),.55,m);r=lathe([(.74,0),(1.12,.0),(1.12,.03),(.74,.03),(.74,0)],mat('rg','#ffe8c0',.15,coat=1,metal=.4,irid=400),p=(0,0,z),sub=False);r.rotation_euler=(.42,.25,0);a=ph();sph((math.cos(a)*1.35,math.sin(a)*1.25,z+.2*math.cos(a)-.3*math.sin(a)),.13,P('#a8f0ff',emit=.3))
F={}
def face(f):F['f-'+f.__name__[2:]]=f;return f
def front(x,z):return -math.sqrt(max(.02,(HR+.02)**2-x*x-(z-HZ)**2))
def lens(pts,s,m,rim,z=HZ+.1,r=.05,dx=.58,tilt=.0):
 s*=1.28;r*=1.2
 for d in(-1,1):
  y=front(d*dx,z)-.12;R=(math.pi/2,tilt*d,d*.38);shape([(x*s,q*s) for x,q in pts],.03,m,(d*dx,y,z),R,b=.045);o=tube([(x*s*1.02,q*s*1.02,0) for x,q in pts],r,rim,cyc=True);o.location=(d*dx,y-.03,z);o.rotation_euler=R
 tube([(-.16,front(.1,z)-.16,z+.08),(0,front(0,z)-.2,z+.12),(.16,front(.1,z)-.16,z+.08)],.05,rim)
 for d in(-1,1):tube([(d*1.0,front(1.0,z)-.02,z+.08),(d*1.27,-.45,z+.1),(d*1.33,.1,z+.1)],.045,rim)
def circ(n=20):return[(math.cos(i/n*6.283),math.sin(i/n*6.283)) for i in range(n)]
def glassy(n,a,b,**k):m=mat('ls'+n,a,.03,coat=1,metal=.55,**k);return ramp(m,[(0,b),(.55,a),(1,b)],lo=HZ-.4,hi=HZ+.6)
@face
def f_smug():
 z=HZ+.12;x=.5;y=front(x,z)-.1;o=tor((x,y,z),.42,.06,GO(),(math.pi/2,0,.38));sph((x,y,z),.4,glassy('mo','#e8fbff','#8fdcff'),(1,.1,1),rot=(0,0,.38));tube([(x+.4,y+.1,z-.1),(x+.62,y+.3,z-.8),(x+.45,y+.05,z-1.45),(x+.2,y-.1,z-2.2)],.025,GO())
@face
def f_sleepy():
 m=mat('sm','#6a5af0',.55,coat=.3,sss=.2);z=HZ+.2;shape([(-1.0,.0),(-.85,.36),(-.3,.42),(0,.3),(.3,.42),(.85,.36),(1.0,0),(.8,-.36),(.3,-.4),(0,-.12),(-.3,-.4),(-.8,-.36)],.1,m,(0,-1.36,z),b=.08,bez=True);tor((0,0,z+.02),1.3,.07,m,sc=(1,1,1.8));w=W()
 for d in(-1,1):tube([(d*.5-.24,-1.52,z+.02),(d*.5-.12,-1.55,z-.1),(d*.5+.12,-1.55,z-.1),(d*.5+.24,-1.52,z+.02)],.035,w)
@face
def f_starry():lens(star(1,.62),.46,glassy('st','#ffe45c','#ff8a10'),P('#ffb000'),r=.045)
@face
def f_wink():
 z=HZ+.15;shape([(-.36,.3),(.36,.3),(.4,-.02),(.2,-.36),(-.2,-.36),(-.4,-.02)],.06,K(),(.48,front(.48,z)-.09,z),(math.pi/2,0,.36),b=.06,bez=True);o=tor((0,0,z+.2),1.31,.045,K());o.rotation_euler=(0,-.28,0);shape(star(.15),.03,GO(),(.5,front(.48,z)-.2,z-.02),(math.pi/2,0,.36),b=.015)
@face
def f_tongue():
 q=.35+.65*(.5-.5*math.cos(ph()));bpy.context.scene.cycles.film_transparent_glass=False;m=P('#ff6ab8',.06,sss=.4);r=.18+.42*q;sph((0,front(0,HZ-.35)-r*.85,HZ-.35),r,m)
@face
def f_cat():
 m=K();z=HZ+.2
 for d in(-1,1):shape([(-.34,0),(.34,0),(.06,.72)],.16,m,(d*.8,-.1,T-.42),(math.pi/2,d*.42,0),b=.09);shape([(-.17,.1),(.17,.1),(.03,.46)],.05,P('#ff8ab8'),(d*.8,-.24,T-.4),(math.pi/2,d*.42,0),b=.03)
 lens([(-1,.5),(-.3,.62),(.5,.35),(.7,-.2),(.1,-.6),(-.7,-.35)],.5,glassy('ct','#8affc8','#0ac88a'),m,r=.07)
 for d in(-1,1):
  for k in(-1,0,1):tube([(d*.5,front(.5,HZ-.35)-.04,HZ-.38+k*.1),(d*1.35,-1.0,HZ-.36+k*.24)],.018,m)
@face
def f_hearts():lens([(16*math.sin(t)**3/17,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in[i/28*6.283 for i in range(28)]],.5,glassy('ht','#ff5a8a','#c8003a'),P('#ff2f64'),r=.05)
@face
def f_shades():lens([(-.95,.55),(.75,.62),(.95,.2),(.6,-.6),(-.2,-.72),(-.8,-.3)],.5,glassy('sh','#3a4a5c','#04080e'),K(),r=.06)
@face
def f_visor():
 z=HZ+.12;b=mat('vb','#0a1018',.05,coat=1);o=lathe([(1.3,-.36),(1.42,-.3),(1.46,0),(1.42,.3),(1.3,.36)],b,p=(0,0,z));tor((0,0,z+.37),1.33,.05,CH());tor((0,0,z-.37),1.33,.05,CH());a=-math.pi/2+.85*math.sin(ph())
 for i in range(5):q=a-.14*(i-2);sph((math.cos(q)*1.44,math.sin(q)*1.44,z),.12-.02*abs(i-2),mat('vs','#8affe8',.2,emit=7,emitcol='#20ffd0'),(1,1,1.5),seg=16)
@face
def f_ski():
 z=HZ+.12;m=mat('sk','#ffffff',.03,coat=1,metal=.7,irid=500);ramp(m,[(0,'#ff4a9c'),(.35,'#ffb030'),(.65,'#38e0c8'),(1,'#5a6aff')],axis='X',lo=-1.1,hi=1.1);o=lathe([(1.28,-.46),(1.44,-.34),(1.5,0),(1.44,.34),(1.28,.46)],m,p=(0,0,z));o.modifiers['s'].angle=math.pi*.86;o.rotation_euler=(0,0,-math.pi/2-math.pi*.43);w=OR();tor((0,0,z),1.3,.1,w,sc=(1,1,2.2))
 for s in(-1,1):tube([(math.cos(-math.pi/2+u)*1.42,math.sin(-math.pi/2+u)*1.42,z+s*.46) for u in[-1.35+i*.27 for i in range(11)]],.075,W())
@face
def f_vr():
 z=HZ+.1;w=W();cube((0,-1.32,z),(1.85,.75,.92),w,b=.26);cube((0,-1.68,z),(1.6,.12,.66),mat('vrs','#0a1420',.05,coat=1),b=.05);tor((0,0,z),1.32,.09,mat('vst','#38424c',.6),sc=(1,1,2.4))
 for i in range(9):cube((-.56+i*.14,-1.76,z),(.08,.03,.06+.4*abs(math.sin(ph()+i*.7))),mat('vre','#58f0ff',.2,emit=3,emitcol='#20c8ff'),b=0)
BACK=('p-wings','p-cape','p-jetpack')
MOVING='h-propeller h-disc h-bowl h-crown h-turbine h-ufo h-cloud h-planet p-fishbowl p-boombox p-pinwheel p-wings p-cape p-jetpack p-koi p-dolphin p-jelly f-tongue f-visor f-vr'.split()
ALL={**H,**F}
def setup(k):
 reset();studio();camera()
 if k not in BACK:
  for o in body(mat('b','#ffffff')):o.is_holdout=True;o.visible_shadow=False;o.visible_glossy=False
 if k in('h-bowl','h-snorkel','p-fishbowl','h-bulb','p-koi','p-dolphin'):bpy.context.scene.cycles.film_transparent_glass=True
 ALL[k]()
def make(k):
 setup(k);render('b/'+k,360,420,40)
 if k in MOVING:savean('b/'+k+'-a',frames(k,lambda:setup(k),spp=16),ms=60 if k in('h-propeller','p-wings','p-jetpack','h-turbine') else 90)
if __name__=='__main__':
 for k in(sys.argv[1:] or list(ALL)):
  try:make(k)
  except Exception as e:
   import traceback;print('FAIL',k,e);traceback.print_exc()

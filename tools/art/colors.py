from buddy import *
G={'sky':('#0a62c8','#1e9cf0','#36b6ff','#8fe4ff'),'lime':('#2f8a08','#6cc81a','#9ae62e','#e2ff8a'),'tangerine':('#d9480a','#ff7a14','#ff9a30','#ffd890'),'bubblegum':('#d6227d','#ff5fae','#ff8ac8','#ffd6ec'),'grape':('#4a1fb0','#7a3fe8','#a06bff','#dcc4ff'),'mint':('#078a78','#1fc8a8','#4fe6c8','#c4fff0'),'cherry':('#9c0a24','#e8203c','#ff4a5c','#ffb0b4'),'sunny':('#e08a00','#ffc018','#ffd83c','#fff6b0'),
'pearl':('#b8a8d8','#e8dcf4','#f8f0ff','#ffffff'),'signal':('#e84a00','#ff6a10','#f4f6f8','#ffffff')}
def wrap(m):
 n=m.node_tree;r=[x for x in n.nodes if x.type=='VALTORGB'][0];s=r.inputs[0].links[0].from_socket;f=n.nodes.new('ShaderNodeMath');f.operation='FRACT';n.links.new(s,f.inputs[0]);n.links.new(f.outputs[0],r.inputs[0])
def spin(m):
 # carry the pattern round in a small circle, so the loop has no seam
 n=m.node_tree;t=[x for x in n.nodes if x.type=='TEX_NOISE'][0];g=t.inputs['Vector'].links[0].from_socket;a=n.nodes.new('ShaderNodeVectorMath');a.inputs[1].default_value=(.3*math.cos(ph()),0,.3*math.sin(ph()));n.links.new(g,a.inputs[0]);n.links.new(a.outputs[0],t.inputs['Vector'])
def stars(inside=True):
 random.seed(4);e=mat('st','#ffffff',emit=9)
 for _ in range(46):
  a=random.uniform(-1.5,1.5);z=random.uniform(.2,4.9);w=1.2-.12*max(0,z-1) if z<2.0 else .3 if z<2.7 else math.sqrt(max(0,1.2**2-(z-HZ)**2))
  x=random.uniform(-w,w)*.92;y=-math.sqrt(max(0,(w+.12)**2-x*x))*.97;sph((x,y-.02,z),random.choice([.018,.025,.04]),e,seg=10)
def clear():bpy.context.scene.cycles.film_transparent_glass=True
def W0():return mat('w0','#ffffff',.3)
def fill_(n,st,top,tr=0):
 w=mat(n,st[1][1],.12,emit=.35,emitcol=st[1][1],trans=tr);ramp(w,st,lo=0,hi=top);n_=w.node_tree;e=n_.nodes['Principled BSDF'];n_.links.new(e.inputs['Base Color'].links[0].from_socket,e.inputs['Emission Color'])
 pr=[(0,.08),(1.0,.1),(1.2,.32),(1.22,.8),(1.17,1.3),(1.0,1.76),(.72,2.05)];o=lathe([p for p in pr if p[1]<top-.05]+[(1.2-.22*max(0,top-1.0),top),(0,top)],w);o.scale=(1,.84,1)
def fill_h(n,st,top,tr=0):
 w=mat(n,st[0][1],.12,emit=.35,emitcol=st[0][1],trans=tr);ramp(w,st,lo=HZ-1.1,hi=top);n_=w.node_tree;e=n_.nodes['Principled BSDF'];n_.links.new(e.inputs['Base Color'].links[0].from_socket,e.inputs['Emission Color']);N=14
 lo=-1.17;hi=top-HZ;lathe([(math.sqrt(max(0,1.17**2-(lo+(hi-lo)*i/N)**2)),HZ+lo+(hi-lo)*i/N) for i in range(N+1)]+[(0,top)],w)
MOVING=('lava','ocean','skyline','globe','soda','galaxy','prism')
def split(ims,n,an,ms=90):
 '''head and body are separate pictures, so they can move apart'''
 cut=round(ims[0].height*256/420)
 for part,box in(('o',(0,0,ims[0].width,cut)),('t',(0,cut,ims[0].width,ims[0].height))):
  out=[]
  for im in ims:c=im.copy();k=__import__('PIL.Image').Image.new('RGBA',im.size,(0,0,0,0));p=c.crop(box);k.paste(p,box[:2]);out.append(k)
  if an:savean(f'b/{part}-{n}-a',out,ms,78)
  else:out[0].save(f'/tmp/art/out/b/{part}-{n}.webp','WEBP',quality=88,method=6,alpha_quality=90)
def make(k):
 for pose in('','yay'):
  setup(k,pose);render('t/c',360,420,48);im=calm(__import__('PIL.Image').Image.open('/tmp/art/raw/t/c.png').convert('RGBA'))
  if pose:split([im],k+'-yay',False);os.remove(f'/tmp/art/out/b/o-{k}-yay.webp')
  else:split([im],k,False)
 if k in MOVING:split(frames(k,lambda:setup(k),spp=18),k,True)
def setup(k,pose=''):
 reset();studio();camera()
 if k in G:
  m=gel(k,*G[k],irid=420 if k=='pearl' else 0)
  body(m,pose)
  if k=='signal':
   for z,t in((.55,.16),(.85,.07)):tor((0,0,z),1.34,t*.5,mat('gr','#3a4148',.3,coat=1),sc=(1,.87,1.6))
 elif k in('chrome','gold'):
  world('#1667c4','#d8f2ff','#ffffff',.9,low='#3a8a1c' if k=='chrome' else '#7a3a00');body(mat(k,'#eef4f8' if k=='chrome' else '#ffb81c',.06,metal=1),pose)
 elif k=='jelly':
  clear();m=mat('j','#c8f4ff',.03,trans=1,ior=1.2,coat=1);body(m,pose);random.seed(2)
  for _ in range(22):z=random.uniform(.3,1.9);w=1.0-.25*z;sph((random.uniform(-w,w),random.uniform(-.5,.3),z),random.uniform(.05,.16),mat('ja','#7fd8f8',.1,emit=.4),seg=20)
  sph((0,.1,1.0),.6,mat('core','#38b4f0',.2,emit=.6,emitcol='#58d0ff'));sph((0,.1,HZ),.55,mat('core','#38b4f0',.2,emit=.6,emitcol='#58d0ff'))
 elif k=='lava':
  clear();m=mat('lv','#ffb070',.04,trans=1,ior=1.08,coat=1);body(m,pose);e=mat('le','#ff2f10',.3,emit=2.4,emitcol='#ff4a10');y=mat('ly','#ffb020',.3,emit=2.8,emitcol='#ffa418')
  mb([(-.5,0,.45,.75),(.5,.1,.4,.8),(0,0,.6+.2*math.sin(ph()),.6)],e,.06)
  for i,(x,r,q,mm) in enumerate(((.45,.3,0,y),(-.4,.26,.5,e),(.05,.22,.25,y))):t=(PH[0]+q)%1;sph((x+.1*math.sin(ph()+i),-.15,.5+t*1.45),r*(1-.5*t),mm,(1,1,1.25))
  for i,(x,r,q,mm) in enumerate(((-.4,.36,0,y),(.4,.28,.4,e),(.05,.24,.7,y))):sph((x,-.1,HZ+.62*math.sin(ph()+q*6.283)),r,mm,(1,1,1.15))
 elif k=='ocean':
  clear();m=mat('oc','#c8f8ff',.03,trans=1,ior=1.08,coat=1);body(m,pose);fill_('ow',[(0,'#04186a'),(.5,'#0a78d8'),(1,'#48e0f4')],1.5+.05*math.sin(ph()));fill_h('oh',[(0,'#0a5ac8'),(1,'#58e4f8')],HZ+.25+.05*math.sin(ph()+1))
  from wear import swim,shape
  f=mat('of','#ff8a1e',.2,emit=.8);swim(f,(0,-1.04,1.0),.75,.05,.17);swim(f,(0,-1.04,.5),.7,.05,.13,2.4);swim(mat('of2','#ffe040',.2,emit=.8),(0,-1.1,HZ-.2),.6,.05,.17,1)
  for i in range(7):q=(PH[0]+i*.31)%1;sph((-.7+i*.23,-.9,.2+q*1.3),.05+.02*(i%3),mat('obb','#e8fcff',.05,emit=.8),seg=12)
 elif k=='terrarium':
  clear();m=mat('tr','#e8fff0',.02,trans=1,ior=1.05,coat=1);body(m,pose);noisecol(d:=mat('trd','#4a2f1c',.9),'#3a2414','#7a5434',6);g=mat('trg','#5ab81a',.6,sss=.2);noisecol(g,'#2f8a14','#a8e03a',5);random.seed(5)
  lathe([(0,.06),(1.0,.08),(1.12,.3),(1.1,.5),(0,.55)],d)
  for i in range(90):a=random.uniform(0,6.28);r=random.uniform(0,1.02);sph((math.cos(a)*r,math.sin(a)*r*.8,.55+random.uniform(0,.12)),random.uniform(.08,.17),g,seg=10)
  for i in range(16):x=random.uniform(-.85,.85);y=random.uniform(-.7,.1);h=random.uniform(.5,1.2)*(1-.35*abs(x));tube([(x,y,.55),(x+random.uniform(-.1,.1),y,.55+h*.6),(x+random.uniform(-.3,.3),y-.1,.55+h)],.035,g,radii=[1.2,1,.4]);sph((x*1.05,y-.1,.6+h),.12,mat('trf'+str(i%3),['#ff7ab8','#ffe040','#8af048'][i%3],.4,emit=.15),(1,.5,1),seg=12)
  tube([(0,.1,HZ-1.1),(.05,.1,HZ-.6),(-.03,.1,HZ-.2)],.1,mat('trb','#7a4a28',.7))
  for i in range(80):a=random.uniform(0,6.28);b_=random.uniform(-1,1);r=.72*random.random()**.3;sph((math.cos(a)*r*math.sqrt(1-b_*b_),math.sin(a)*r*math.sqrt(1-b_*b_),HZ+.15+r*b_*.75),random.uniform(.1,.18),g,seg=10)
  for i in range(7):sph((.6*math.cos(i*2.1),-.62-.1*math.sin(i),HZ+.15+.45*math.sin(i*1.7)),.09,mat('tro','#ff5a3c',.2,coat=1,emit=.2),seg=14)
 elif k=='skyline':
  clear();m=mat('sy','#e4f8ff',.02,trans=1,ior=1.05,coat=1);body(m,pose);ground=mat('syg','#6ad01c',.5,sss=.2);lathe([(0,.06),(1.0,.08),(1.12,.28),(1.05,.42),(0,.48)],ground);random.seed(3)
  for i,(x,y,h,w) in enumerate(((-.78,-.1,.75,.24),(-.42,-.3,1.15,.28),(0,-.05,1.45,.32),(.4,-.32,1.05,.26),(.76,-.1,.7,.24),(-.2,-.6,.6,.2),(.18,-.62,.75,.2))):
   lathe([(w*.9,0),(w,.1),(w*.8,h*.7),(w*.35,h*.96),(0,h)],mat('syt'+str(i%2),['#38b8f0','#b8ecff'][i%2],.06,coat=1,metal=.5,emit=.2,emitcol='#58d0ff'),p=(x,y,.42),steps=32)
   for j in range(int(h/.16)):tor((x,y,.55+j*.15),w*(1-.25*(j*.15/h)),.014,W0())
  for i in range(9):sph((random.uniform(-.9,.9),-.75,.5),.09,mat('sytr','#3f9a14',.6),seg=10)
  sph((0,.1,HZ),.62,mat('sys','#ffe060',.3,emit=2.2,emitcol='#ffc820'));cm=mat('syc','#ffffff',.6,emit=.35);a=.25*math.sin(ph())
  mb([(-.45+a,-.55,HZ-.35,.4),(-.05+a,-.65,HZ-.4,.46),(.38+a,-.55,HZ-.38,.38),(-.1+a,-.6,HZ-.18,.36)],cm,.05)
 elif k=='globe':
  clear();m=mat('gb','#e8f8ff',.02,trans=1,ior=1.05,coat=1);body(m,pose);sn=mat('gbs','#ffffff',.6,sss=.3,emit=.1);lathe([(0,.06),(1.0,.08),(1.12,.3),(1.0,.62),(.5,.78),(0,.82)],sn)
  for x,y,h in((-.55,-.2,1.0),(.5,-.1,1.2),(.05,-.45,.8)):
   for i in range(3):cyl((x,y,.75+h*(.12+i*.25)),h*.3*(1-i*.26),h*.36,mat('gbp','#1f9a6a',.4,coat=.5),r2=.01,b=0,v=20);cyl((x,y,.8+h*(.12+i*.25)),h*.2*(1-i*.26),h*.3,sn,r2=.01,b=0,v=20)
  random.seed(8);dt=mat('gbd','#ffffff',.5,emit=1.6)
  for i in range(46):
   q=(random.random()-PH[0])%1;x=random.uniform(-.9,.9);y=random.uniform(-.7,.3);z=.8+q*1.1 if i%2 else HZ-.95+q*1.9;w=math.sqrt(max(0,1.0-((z-HZ)/1.1)**2)) if not i%2 else 1-.3*q;sph((x*w+.06*math.sin(ph()+i),y*w,z),random.uniform(.03,.065),dt,seg=8)
  sph((0,.1,HZ-.72),.62,sn,(1.2,1,.5));sph((0,-.1,HZ-.3),.3,sn);sph((0,-.1,HZ+.12),.21,sn);cyl((0,-.1,HZ+.33),.2,.05,mat('gbh','#e83a3c',.3),b=.01);cyl((0,-.1,HZ+.45),.13,.2,mat('gbh','#e83a3c',.3),b=.01)
 elif k=='soda':
  clear();m=mat('so','#ffe8f4',.02,trans=1,ior=1.06,coat=1);body(m,pose);fill_('sow',[(0,'#ff2f8a'),(.5,'#ff7a3c'),(1,'#ffd84a')],1.9,.45);fill_h('soh',[(0,'#ff6a4a'),(1,'#ffe060')],HZ+.45,.45)
  random.seed(6);bb=mat('sob','#fff6e0',.05,emit=1.1)
  for i in range(48):
   q=(random.random()+PH[0]*(1+i%2))%1;h=i%3==0;z=.15+q*1.7 if not h else HZ-1+q*1.45;w=(1.15-.2*z) if not h else math.sqrt(max(0,1.15-(z-HZ)**2));x=random.uniform(-.9,.9)*w;sph((x,-math.sqrt(max(0,(w*.95)**2-x*x))*.86,z),random.uniform(.03,.085),bb,seg=12)
 elif k=='galaxy':
  m=mat('gx','#3a1fa0',.08,coat=1);noisecol(m,'#07052a','#8a2fd0',1.1,6,.38,.72,distort=1.2);n=m.node_tree;[setattr(x.inputs['W'],'default_value',0) for x in n.nodes if x.type=='TEX_NOISE' and 'W' in x.inputs];spin(m);e=n.nodes['Principled BSDF'];src=e.inputs['Base Color'].links[0].from_socket;n.links.new(src,e.inputs['Emission Color']);e.inputs['Emission Strength'].default_value=.75;body(m,pose);stars()
 elif k=='melon':
  m=gel(k,'#0f6a24','#3fae3a','#f0344e','#ff6f7e',sss=.3);r=[n for n in m.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp;e=r.elements;[e.remove(e[1]) for _ in range(len(e)-2)];e[0].color=hexc('#1f8a2c');e[1].color=hexc('#ff7a88');[setattr(e.new(p),'color',hexc(h)) for p,h in((.055,'#58c040'),(.1,'#f4ffe0'),(.15,'#f0344e'),(.45,'#e02844'),(.52,'#ff5a6c'),(.75,'#f0344e'))];body(m,pose)
  s=mat('sd','#1a0608',.15,coat=1)
  for x,z in((-.6,1.5),(.1,1.9),(.65,1.35),(-.15,1.3),(.42,2.3),(-.45,2.2),(-.75,4.5),(.8,4.4),(0,4.75)):
   w=1.28-.1*max(0,z-1.2) if z<2.4 else math.sqrt(max(0,HR**2-(z-HZ)**2));y=-math.sqrt(max(.01,(w+.13)**2-x*x)) if z<2.6 else -math.sqrt(max(.01,w*w-x*x))
   sph((x,y*.97,z),.075,s,(.75,.5,1.3),seg=16)
 elif k=='prism':
  m=mat('pr','#ffffff',.06,coat=1,sss=.2,irid=520);ramp(m,[(0,'#8a4aff'),(.18,'#2f9cff'),(.36,'#28d890'),(.54,'#ffe030'),(.74,'#ff8a30'),(1,'#8a4aff')],lo=-5.1*PH[0],hi=5.1-5.1*PH[0]);[setattr(x,'clamp',False) or setattr(x.inputs['To Max'],'default_value',1) for x in m.node_tree.nodes if x.type=='MAP_RANGE'];wrap(m);body(m,pose)
 elif k=='metro': # the silhouette look: black vinyl with a hot rim
  body(mat('mt','#050507',.18,coat=1),pose);area((-4,3,4),(0,0,2.5),3,900,'#ff2fa0',5);area((4,3,3),(0,0,2.5),3,900,'#8aff2a',5)
 elif k=='slime':
  m=mat('sl','#8aff3c',.05,trans=.85,ior=1.2,coat=1,emit=.06,emitcol='#5aff10');body(m,pose);mb([(0,0,.9,1.2),(0,0,1.8,.8)],mat('si','#2fd010',.3,emit=.25,emitcol='#58f020'))
if __name__=='__main__':
 for k in(sys.argv[1:] or'sky lime tangerine bubblegum sunny mint grape cherry chrome gold melon jelly lava ocean galaxy prism pearl signal metro slime terrarium skyline globe soda'.split()):make(k)

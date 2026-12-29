from buddy import *
G={'sky':('#0a62c8','#1e9cf0','#36b6ff','#8fe4ff'),'lime':('#2f8a08','#6cc81a','#9ae62e','#e2ff8a'),'tangerine':('#d9480a','#ff7a14','#ff9a30','#ffd890'),'bubblegum':('#d6227d','#ff5fae','#ff8ac8','#ffd6ec'),'grape':('#4a1fb0','#7a3fe8','#a06bff','#dcc4ff'),'mint':('#078a78','#1fc8a8','#4fe6c8','#c4fff0'),'cherry':('#9c0a24','#e8203c','#ff4a5c','#ffb0b4'),'sunny':('#e08a00','#ffc018','#ffd83c','#fff6b0'),
'pearl':('#b8a8d8','#e8dcf4','#f8f0ff','#ffffff'),'signal':('#e84a00','#ff6a10','#f4f6f8','#ffffff')}
def stars(inside=True):
 random.seed(4);e=mat('st','#ffffff',emit=9)
 for _ in range(46):
  a=random.uniform(-1.5,1.5);z=random.uniform(.2,4.9);w=1.45-.24*z if z<2.6 else math.sqrt(max(0,1.2**2-(z-HZ)**2))
  x=random.uniform(-w,w)*.92;y=-math.sqrt(max(0,(w+.12)**2-x*x))*.97;sph((x,y-.02,z),random.choice([.018,.025,.04]),e,seg=10)
def make(k):
 reset();studio();camera()
 if k in G:
  m=gel(k,*G[k],irid=420 if k=='pearl' else 0)
  body(m)
  if k=='signal':
   for z,t in((1.0,.16),(1.38,.07)):tor((0,0,z),1.56-.12*(z-1),t*.5,mat('gr','#3a4148',.3,coat=1),sc=(1,1,1.6))
 elif k in('chrome','gold'):
  world('#1667c4','#d8f2ff','#ffffff',.9,low='#3a8a1c' if k=='chrome' else '#7a3a00');body(mat(k,'#eef4f8' if k=='chrome' else '#ffb81c',.06,metal=1))
 elif k=='jelly':
  bpy.context.scene.cycles.film_transparent_glass=True
  m=mat('j','#c8f4ff',.03,trans=1,ior=1.25,coat=1);body(m);g=mat('jb','#ffffff',.02,trans=1,ior=1.02,coat=1);random.seed(2)
  for _ in range(16):sph((random.uniform(-1,1),random.uniform(-.5,.3),random.uniform(.3,2.3)),random.uniform(.05,.2),mat('ja','#7fd8f8',.1,emit=.4),seg=20)
  sph((0,.2,1.1),.72,mat('core','#38b4f0',.2,emit=.5,emitcol='#58d0ff'))
 elif k=='lava':
  bpy.context.scene.cycles.film_transparent_glass=True
  m=mat('lv','#ff8a3c',.04,trans=.92,ior=1.18,coat=1);body(m);e=mat('le','#ff2f10',.3,emit=2.2,emitcol='#ff4a10');y=mat('ly','#ffb020',.3,emit=2.6,emitcol='#ffa418')
  mb([(-.5,0,.5,.75),(.5,.1,.4,.8),(0,0,.95,.6)],e);mb([(.35,-.2,1.8,.42),(.42,-.2,2.1,.3)],y);sph((-.45,-.2,1.75),.26,e);sph((-.35,-.1,3.5),.34,y);sph((.4,-.1,4.1),.22,e);sph((.1,-.2,2.4),.13,y)
 elif k=='ocean':
  bpy.context.scene.cycles.film_transparent_glass=True
  m=mat('oc','#7ff0ff',.03,trans=.95,ior=1.15,coat=1);body(m)
  w=mat('ow','#0a6ad0',.15,emit=.25,emitcol='#0a8af0');ramp(w,[(0,'#041a5c'),(.6,'#0a6ad0'),(1,'#38d8f0')],lo=0,hi=2.2);lathe([(0,.08),(1.05,.1),(1.36,.42),(1.3,1.0),(1.12,1.55),(1.1,1.62),(0,1.5)],w)
  f=mat('of','#ff8a1e',.2,emit=.7)
  for x,z,s in((-.4,.9,1),(.5,.55,.8)):sph((x,-1.12,z),.16*s,f,(1.5,.5,1));shape([(0,0),(.22*s,.16*s),(.2*s,0),(.22*s,-.16*s)],.03,f,(x+.2*s,-1.12,z),b=.01)
  sph((0,0,HZ),.8,mat('oh','#38c8f0',.3,emit=.35))
 elif k=='galaxy':
  m=mat('gx','#3a1fa0',.08,coat=1);noisecol(m,'#07052a','#8a2fd0',1.1,6,.38,.72,distort=1.2);n=m.node_tree;e=n.nodes['Principled BSDF'];src=e.inputs['Base Color'].links[0].from_socket;n.links.new(src,e.inputs['Emission Color']);e.inputs['Emission Strength'].default_value=.75;body(m);stars()
 elif k=='melon':
  m=gel(k,'#0f6a24','#3fae3a','#f0344e','#ff6f7e',sss=.3);r=[n for n in m.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp;e=r.elements;e[0].position=.0;e[1].position=.1;e[2].position=.2;e[1].color=hexc('#4fc040');e.new(.145).color=hexc('#f4ffe0');body(m)
  s=mat('sd','#1a0608',.15,coat=1)
  for x,z in((-.6,1.5),(.1,1.9),(.65,1.35),(-.15,1.3),(.42,2.3),(-.45,2.2),(-.75,4.5),(.8,4.4),(0,4.75)):
   w=1.4-.25*z if z<2.6 else math.sqrt(max(0,HR**2-(z-HZ)**2));y=-math.sqrt(max(.01,(w+.13)**2-x*x)) if z<2.6 else -math.sqrt(max(.01,w*w-x*x))
   sph((x,y*.97,z),.075,s,(.75,.5,1.3),seg=16)
 elif k=='prism':
  m=mat('pr','#ffffff',.06,coat=1,sss=.2,irid=520);ramp(m,[(0,'#8a4aff'),(.18,'#2f9cff'),(.36,'#28d890'),(.54,'#ffe030'),(.74,'#ff8a30'),(1,'#ff4aa8')],lo=0,hi=5.1);body(m)
 elif k=='metro': # the silhouette look: black vinyl with a hot rim
  body(mat('mt','#050507',.18,coat=1));area((-4,3,4),(0,0,2.5),3,900,'#ff2fa0',5);area((4,3,3),(0,0,2.5),3,900,'#8aff2a',5)
 elif k=='slime':
  m=mat('sl','#8aff3c',.05,trans=.85,ior=1.2,coat=1,emit=.06,emitcol='#5aff10');body(m);mb([(0,0,.9,1.2),(0,0,1.8,.8)],mat('si','#2fd010',.3,emit=.25,emitcol='#58f020'))
 render('b/c-'+k,360,420,56)
if __name__=='__main__':
 for k in(sys.argv[1:] or['sky','lime','tangerine','bubblegum','sunny','mint','grape','cherry','chrome','gold','melon','jelly','lava','ocean','galaxy','prism','pearl','signal','metro','slime']):make(k)

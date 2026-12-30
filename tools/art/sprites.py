from bits2 import *
from wear import swim
W2={}
def sp(n,w,h,o,to=(0,0,1.2),up=.3,spp=40,glass=False,an=0,ms=90):
 def d(f):
  def go():
   def b():reset();studio();cam((0,-24,to[2]+up),to,ortho=o);bpy.context.scene.cycles.film_transparent_glass=glass;f()
   PH[0]=0;b();render('w/'+n,w,h,spp,q=86)
   if an:savean('w/'+n+'-a',frames(n,b,n=an,w=w,h=h,spp=16),ms,74)
  W2[n]=go;return f
 return d
@sp('kelp',150,520,7,(0,0,3.4),0)
def _():
 m=gm('#2f8a3a','#9ae04a',1.2)
 tube([(0,0,0),(.25,0,1.8),(-.25,0,3.6),(.2,0,5.4),(0,0,6.7)],.07,m)
 for i in range(13):z=.4+i*.48;s=1 if i%2 else -1;x=.25*math.sin(z*.9);leaf((x,0,z),1.0-.03*i,.42,(math.pi/2,s*1.05,0),m)
@sp('reef',560,300,8,(0,0,1.5),.5)
def _():
 for i,(x,c,s) in enumerate(((-2.9,'#ff5a7a',2.6),(-1.5,'#ffb020',2.0),(0,'#c06bff',2.8),(1.6,'#ff7a3a',2.1),(2.9,'#38d8c8',2.5))):coral((x,.2*(i%2),-.2),s,c,i,11)
 for i in range(9):sph((-3.6+i*.9,-.8,-.05),.32+.12*(i%3),mat('rk','#c8a070',.8),(1.3,1,.7))
@sp('whale',560,260,7.6,(0,0,1.2),0,an=16,ms=120)
def _():
 m=mat('wh','#3a78d8',.12,coat=1,sss=.2);ramp(m,[(0,'#e4f4ff'),(.32,'#8ac8f4'),(.5,'#2a68c8'),(1,'#123a8c')],lo=.1,hi=2.5);t=math.sin(ph());o=mb([(-1.6,0,1.3,2.0),(-.6,0,1.3,2.1),(.5,0,1.35,1.7),(1.4,0,1.45,1.25),(2.2,0,1.55+.1*t,.85),(2.85,0,1.62+.25*t,.6)],m,.07)
 for s in(-1,1):shape([(0,0),(.7,.28),(1.0,.75),(.35,.5)],.08,m,(3.0,0,1.65+.32*t),(math.pi/2-1.1*s,-.15*t,.0),b=.05,bez=True)
 shape([(0,0),(.5,-.5),(1.2,-.95),(.75,-.1)],.1,m,(-.8,-1.2,.85),(math.pi/2,.25*t,0),b=.05,bez=True)
 for i in range(5):tube([(-2.5+i*.02,-1.0-.05*i,.62+i*.1),(-1.7,-1.35,.5+i*.09),(-.9,-1.42,.52+i*.08)],.02,mat('whl','#ffffff',.4))
@sp('jelly',240,330,4.4,(0,0,1.7),0,glass=True,an=16)
def _():
 q=.5+.5*math.sin(ph());w=1+.12*q;j=mat('gj','#8a5aff',.06,trans=.5,ior=1.1,coat=1,emit=.6,emitcol='#6a5aff');ramp(j,[(0,'#38f0ff'),(.5,'#8a6aff'),(1,'#ff8ae8')],lo=2,hi=3.6);lathe([(1.15*w,2.0),(1.3*w,2.1),(1.2*w,2.7),(.8*w,3.3),(.35*w,3.6),(0,3.65)],j);tor((0,0,2.08),1.24*w,.06,mat('gjr','#a8ffff',.2,emit=3,emitcol='#58f4ff'));sph((0,-.2,2.7),.4,mat('gjc','#ffd0ff',.2,emit=1.5,emitcol='#ff8af0'))
 for i in range(9):a=i/9*6.283;r=.8;tube([(math.cos(a)*r+.1*k*math.sin(ph()+i+k*1.1),math.sin(a)*r,2.1-k*.55) for k in range(5)],.07,mat('gjt'+str(i%2),['#ff9aec','#7ae8ff'][i%2],.1,coat=1,emit=.7),radii=[1.2,1,.8,.5,.2])
@sp('sub',360,300,5.4,(0,0,1.7),.3,glass=False,an=12,ms=60)
def _():
 y=P('#ffc21c',.1,sss=.2);sph((0,0,1.4),1.5,y,(1.45,1,.95));cube((.1,0,2.85),(1.1,.9,.6),y,b=.2);tube([(.3,0,3.0),(.3,0,3.7),(-.15,0,3.75)],.09,CH())
 for x in(-1.15,0,1.15):tor((x,-1.4+.22*abs(x),1.5),.42,.1,CH(),(math.pi/2,0,x*.28));sph((x,-1.36+.22*abs(x),1.5),.42,mat('win','#7ae8ff',.04,coat=1,emit=.7,emitcol='#38c8ff'),(1,.3,1),rot=(0,0,x*.28))
 cyl((2.25,0,1.4),.16,.4,CH(),(0,math.pi/2,0))
 for i in range(3):a=ph()/3+i*2.094;sph((2.5,math.cos(a)*.42,1.4+math.sin(a)*.42),.42,P('#ff5a3c'),(.18,1 if abs(math.cos(a))>.5 else .5,1 if abs(math.sin(a))>.5 else .5))
 sph((-2.2,-.2,1.2),.22,mat('hl2','#fffbe0',.2,emit=6,emitcol='#fff0a0'));tor((0,0,1.4),1.49,.05,P('#ff5a3c'),(0,math.pi/2,0),(1,1,1))
@sp('pin',260,260,2.7,(0,0,0),0)
def _():
 cs=['#ff4a7a','#ffca20','#38c8f0','#6ad01c']
 for i in range(8):shape([(0,0),(1.15,.06),(.74,.5),(.34,.36)],.05,P(cs[i%4]),(0,0,0),(math.pi/2,i*math.pi/4,0),b=.03)
 sph((0,-.12,0),.17,W())
@sp('rotor',420,420,4.4,(0,0,0),0)
def _():
 w=W()
 for i in range(3):shape([(0,-.09),(.45,-.2),(1.4,-.14),(2.1,0),(1.0,.1),(0,.09)],.05,w,(0,0,0),(math.pi/2,-i*2*math.pi/3-math.pi/2,0),b=.03,bez=True)
 sph((0,-.1,0),.24,w)
@sp('mast',70,520,7,(0,0,3.4),0)
def _():lathe([(.24,0),(.1,6.7),(0,6.75)],W(),sub=False)
@sp('sun',460,460,4.4,(0,0,0),0)
def _():
 for i in range(16):shape([(-.2,1.3),(.2,1.3),(.06,1.3+(.62 if i%2 else .85)),(-.06,1.3+(.62 if i%2 else .85))],.12,P('#ff9a10' if i%2 else '#ffc81c',.1),(0,.3,0),(math.pi/2,i*math.pi/8,0),b=.06)
 m=mat('sunb','#ffc818',.05,coat=1,sss=.3,emit=.25,emitcol='#ffb000');sph((0,0,0),1.35,m,(1,.7,1));tor((0,-.4,0),1.0,.05,mat('sunr','#fff6c0',.1,emit=.6),(math.pi/2,0,0))
@sp('speaker',300,470,5.6,(0,0,2.5),.2,an=10,ms=50)
def _():
 t=max(0,math.sin(ph()))**2;k=mat('spk','#101018',.12,coat=1);cube((0,0,2.5),(3.1,1.4,5.0),k,b=.22)
 for z,r,c in((1.5,1.15,'#ff2fa0'),(3.75,.72,'#8ae010')):tor((0,-.72,z),r,.09,mat('nr'+c,c,.2,emit=1.2+2*t,emitcol=c),(math.pi/2,0,0));cyl((0,-.7-.1*t,z),r*.86,.1,mat('cn','#34343f',.35,coat=.5),(math.pi/2,0,0));sph((0,-.76-.24*t,z),r*.42,k,(1,.55,1))
@sp('splat',300,260,4.6,(0,0,1.1),0)
def _():
 r=random.Random(3);m=P('#ff2fa0',.08);mb([(r.uniform(-1,1),0,1.1+r.uniform(-.8,.8),r.uniform(.5,.95)) for _ in range(10)]+[(r.uniform(-1.9,1.9),0,1.1+r.uniform(-1.6,1.6),r.uniform(.22,.4)) for _ in range(9)],m,.06)
@sp('hook',150,420,5.6,(0,0,2.8),0)
def _():
 tube([(0,0,5.6),(0,0,2.6)],.05,K());cube((0,0,2.3),(.9,.7,.7),OR(),b=.12);cyl((0,-.4,2.3),.18,.1,W(),(math.pi/2,0,0));tube([(0,0,2.0),(0,0,1.5),(.5,0,1.2),(.42,0,.6),(-.15,0,.5),(-.42,0,.95)],.13,CH())
@sp('blimp',520,270,7.4,(0,0,1.8),0)
def _():
 m=P('#ffffff',.1);sph((0,0,2.1),1.4,m,(2.3,1,1));tor((-.8,0,2.1),1.34,.1,OR(),(0,math.pi/2,0));tor((.9,0,2.1),1.3,.05,K(),(0,math.pi/2,0))
 for a in(0,1):shape([(0,0),(1.2,.55),(1.35,1.15),(.6,1.0)],.08,OR(),(2.1,0,2.4 if a==0 else 1.8),(math.pi/2+math.pi*a,0,0),b=.04)
 cube((-.2,0,.55),(1.7,.6,.45),mat('gon','#3a444c',.2,coat=1),b=.14)
@sp('tubeb',220,560,7.4,(0,0,3.6),0,glass=True)
def _():
 lathe([(1.0,.3),(1.0,6.7)],mat('tbg','#ffe0f8',.02,trans=1,ior=1.05,coat=1),sub=False);
 for z in(.2,6.9):lathe([(0,z-.35),(1.2,z-.35),(1.25,z-.2),(1.25,z+.2),(1.2,z+.35),(0,z+.35)],P('#ff4ab8',.08));tor((0,0,z),1.25,.08,GO())
@sp('gear',240,240,2.9,(0,0,0),0)
def _():
 m=P('#ff7ad0',.1);cyl((0,0,0),1.0,.4,m,(math.pi/2,0,0),b=.08);tor((0,-.2,0),.62,.07,W(),(math.pi/2,0,0));sph((0,-.2,0),.26,W(),(1,.5,1))
 for i in range(10):a=i*.628;cube((math.cos(a)*1.12,0,math.sin(a)*1.12),(.4,.38,.34),m,(0,-a,0),b=.08)
@sp('crowd',420,250,7,(0,0,1.7),.2)
def _():
 for x,y,c in((-2.2,.3,'#ff5a9c'),(0,-.3,'#8a5af0'),(2.2,.3,'#ffb020')):
  n=set(bpy.context.scene.objects);body(gel('cr'+c,c,c,c,'#ffffff'));e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e)
  for o in set(bpy.context.scene.objects)-n-{e}:o.parent=e
  e.scale=(.66,)*3;e.location=(x,y,0)
@sp('disco',220,260,3.2,(0,0,.4),0)
def _():
 bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=1.15);o=bpy.context.object;fin(o,mat('dsc','#f0f4ff',.05,metal=1),False);[delete(o) for o in list(bpy.context.scene.objects) if o.type=='LIGHT'];area((-2.5,-4,4),(0,0,0),2,300,'#ffffff');o.rotation_euler=(.35,.2,.3);area((-3,-3,1),(0,0,0),1.5,260,'#ff4ab0');area((3,-3,1),(0,0,0),1.5,260,'#38c8ff');tube([(0,0,1.1),(0,0,2.2)],.05,GO())
@sp('lantern',170,300,4,(0,0,1.6),0)
def _():
 lathe([(.4,.2),(.95,.5),(1.15,1.3),(.95,2.1),(.4,2.4)],mat('ltn','#fff0c8',.5,emit=1.2,emitcol='#ffc868'));[tor((0,0,.45+i*.28),[.9,1.05,1.13,1.13,1.05,.9,.9][i],.02,mat('ltr','#a8683a',.6)) for i in range(7)]
 for z in(.15,2.45):cyl((0,0,z),.45,.16,K())
 tube([(0,0,2.5),(0,0,3.6)],.03,K());tube([(0,0,.1),(0,0,-.35)],.05,P('#e8303c'))
@sp('bough',620,330,8,(0,0,0),0)
def _():
 tube([(4,0,1.4),(2,0,.9),(0,0,.7),(-2.4,0,.1),(-3.4,0,-.4)],.13,mat('bgh','#5a3420',.8),radii=[2,1.5,1.1,.6,.2]);r=random.Random(2);cs=['#e8401c','#ff7a1c','#ffb020']
 for i in range(85):
  t=r.random();x=3.8-7.2*t;z=1.35-1.6*t*t-.1+r.uniform(-.75,.5);a=r.uniform(0,6.28);s=r.uniform(.3,.5);shape([(math.sin(q)*l*s,math.cos(q)*l*s) for q,l in((0,1.2),(.35,.55),(.9,1.1),(1.35,.45),(2.0,.8),(2.7,.35),(3.14,.5),(3.58,.35),(4.28,.8),(4.93,.45),(5.38,1.1),(5.93,.55))],.02,P(cs[i%3],.4,sss=.2),(x,r.uniform(-.4,.3),z),(math.pi/2+r.uniform(-.4,.4),a,r.uniform(-.4,.4)),b=.012)
@sp('koi',300,170,4,(0,0,0),0,an=14)
def _():
 cam((0,-1,24),(0,0,0),ortho=4);w=P('#fff6ee',.12,sss=.2);o=P('#ff5a14',.12);t=lambda x:.22*math.sin(ph()-x*1.4)*(x+1.6)/2.6
 tube([(-1.5+i*.35,t(-1.5+i*.35),0) for i in range(9)],.42,w,radii=[.4,.9,1.1,1.1,1,.8,.6,.4,.2]);
 for x,r in((-.9,.3),(.1,.26),(.8,.17)):sph((x,t(x),.27),r,o,(1.3,1,.6))
 for s in(-1,1):shape([(0,0),(.3,s*.55),(.62,s*.5),(.35,0)],.02,w,(-.6,t(-.6)+s*.25,0),(0,0,0),b=.02,bez=True)
 shape([(0,0),(.75,.42),(.5,0),(.75,-.42)],.02,o,(1.2,t(1.2),0),(0,0,.5*math.cos(ph()-1.7)),b=.02,bez=True)
@sp('lily',230,150,4,(0,0,0),0)
def _():
 cam((0,-9,20),(0,0,0),ortho=4);cyl((0,0,0),1.4,.08,gm('#3f9a1c','#8ad84a',1.5),b=.03);
 for i in range(9):a=i*.698;leaf((.3+math.cos(a)*.1,math.sin(a)*.1,.1),.62,.34,(.7,0,a-1.57),P('#ff9ac8',.3,sss=.3))
 sph((.3,0,.25),.16,P('#ffd020'))
@sp('grass',900,170,12,(0,0,.9),0)
def _():
 r=np.random.default_rng(5);grass([(r.uniform(-6.3,6.3),r.uniform(-1.2,1.2),-.3) for _ in range(5200)],gm('#3f9a10','#b8f048',1.2),1.35,.05,.5);
 for i in range(16):x=r.uniform(-5.8,5.8);z=r.uniform(1.0,1.6);y=-1.3;[sph((x+math.cos(a)*.14,y,z+math.sin(a)*.14),.1,W(),(1,.4,1),seg=10) for a in[k*1.257 for k in range(5)]];sph((x,y-.08,z),.09,P('#ffc820'),seg=10)
@sp('note',90,120,2.6,(0,0,1.1),0)
def _():
 m=P('#38c8f0',.08);sph((-.35,0,.35),.42,m,(1.2,.8,.9));tube([(.05,0,.4),(.05,0,2.0)],.09,m);tube([(.05,0,2.0),(.5,0,1.75),(.6,0,1.2)],.14,m,radii=[1.2,1,.3])
@sp('glint',90,90,2.4,(0,0,0),0)
def _():shape([(math.sin(i*math.pi/4)*(1.1 if i%2==0 else .24),math.cos(i*math.pi/4)*(1.1 if i%2==0 else .24)) for i in range(8)],.1,mat('gt','#fff6c8',.05,coat=1,emit=.7,emitcol='#ffd84a'),(0,0,0),b=.06)
@sp('deck',1700,470,18,(0,0,-1.1),5.2,56)
def _():
 # the lobby deck: a long sweep of glass over water, with a lit edge and grass at both ends
 g=mat('dk','#dff6ff',.04,coat=1,metal=.25,spec=.8);ramp(g,[(0,'#8fd8f4'),(.5,'#e8faff'),(1,'#b8ecff')],axis='X',lo=-8,hi=8);lathe([(0,0),(8.2,0),(8.35,-.08),(8.4,-.3),(8.2,-.42),(0,-.42)],g,steps=128).scale=(1,.36,1)
 e=mat('dke','#9af4ff',.2,emit=3,emitcol='#38d8ff');t=tor((0,0,-.55),8.25,.09,e);t.scale=(1,.36,1);lathe([(8.1,-.62),(7.9,-1.1),(6.4,-1.5),(3,-1.9),(0,-2.0)],P('#38a8e8',.08,metal=.3),steps=128).scale=(1,.36,1)
 for i in(1,2,3):t=tor((0,0,.005),8.2*i/3.6,.02,mat('dkl','#ffffff',.2,emit=.5));t.scale=(1,.36,.4)
 r=np.random.default_rng(2)
 for s in(-1,1):
  pts=[(s*(7.0+.9*math.cos(a)*q),-.25+1.0*math.sin(a)*q,.0) for a,q in zip(r.uniform(0,6.28,900),r.uniform(0,1,900)**.5)];grass(pts,gm('#4aa810','#c8f850',1.5),.55,.03,.4)
  for i in range(6):x=s*(6.6+r.uniform(0,1.1));y=r.uniform(-1.2,.3);sph((x,y,.5),.13,P(['#ffffff','#ff8ac0','#ffd020'][i%3],.3),(1,1,.6),seg=14)
# The urchin everybody passes round: a glassy ball with glowing spines, no face, alive because the spines breathe.
@sp('urchin',380,380,5.2,(0,0,0),0,an=14,ms=80)
def _():
 q=ph();m=mat('ub','#7a3aff',.06,coat=1,sss=.25,emit=.35,emitcol='#5a1ad8');ramp(m,[(0,'#2a0a78'),(.55,'#7a3aff'),(1,'#ff8ae8')],lo=-1.2,hi=1.3);sph((0,0,0),1.18,m);tip=mat('ut','#ffe08a',.15,emit=2.4,emitcol='#ffb02a');sp=mat('us','#a86aff',.1,coat=1,emit=.35,emitcol='#8a3aff');n=86
 for i in range(n):
  z=1-2*(i+.5)/n;a=i*2.39996;r=math.sqrt(1-z*z);d=Vector((r*math.cos(a),r*math.sin(a),z))
  if d.y>.45:continue
  l=(.95 if i%3 else .72)*(1+.13*math.sin(q+i*1.7));sw=Vector((math.sin(q+i)*.06,0,math.cos(q+i*1.3)*.06));p0=d*1.05;p1=d*(1.12+l*.55)+sw*.5;p2=d*(1.12+l)+sw
  tube([tuple(p0),tuple(p1),tuple(p2)],.085,sp,radii=[1.3,.8,.28]);sph(tuple(p2),.05,tip,seg=12)

if __name__=='__main__':
 for d in('raw/w','out/w'):os.makedirs(d,exist_ok=True)
 for n in(sys.argv[1:] or list(W2)):
  try:W2[n]()
  except Exception as e:
   import traceback;print('FAIL',n,e);traceback.print_exc()

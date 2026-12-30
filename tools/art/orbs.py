# The eight games, each a small world in a glass orb. One shape, one light, one accent colour apiece.
from bits2 import *
from wear import swim
O={}
C=(0,0,1.7);R=1.62
def orb(f):O[f.__name__[2:]]=f;return f
def grp(fn,at=(0,0,0),rot=(0,0,0),s=1):
 b=set(bpy.context.scene.objects);fn();n=set(bpy.context.scene.objects)-b;e=bpy.data.objects.new('g',None);bpy.context.collection.objects.link(e)
 for o in n:
  if not o.parent:o.parent=e
 e.location=at;e.rotation_euler=rot;e.scale=(s,)*3;return e
def bowl(m,top=.95,wave=0):
 "whatever fills the bottom of the orb"
 r=R-.09;z0=C[2];p=[(math.sin(a)*r,z0-math.cos(a)*r) for a in[i/24*math.pi for i in range(25)] if z0-math.cos(a)*r<top];w=math.sqrt(max(0,r*r-(top-z0)**2));return lathe(p+[(w,top),(w*.55,top+wave),(0,top+wave)],m)
@orb
def o_reel():
 bowl(mat('os','#fff4dc',.7,sss=.2),.62,.12);bpy.ops.mesh.primitive_uv_sphere_add(radius=.01);f=P('#ff7a1e',.12,emit=.15)
 swim(f,(0,-.1,1.75+.1*math.sin(ph()*2)),.82,.55,.36);swim(f,(0,-.1,1.25+.06*math.sin(ph()*2+1)),.6,.45,.17,2.6);swim(f,(0,-.1,2.25),.5,.4,.15,4)
 coral((-.62,.3,.6),1.0,'#ff8ab0',1,8);coral((.62,.35,.6),.8,'#38d0c8',4,8)
 for i in range(5):q=(PH[0]+i*.2)%1;sph((.55*math.sin(i*2.3),-.5,.9+q*1.9),.05+.02*(i%3),GL())
@orb
def o_spell():
 w=mat('ow','#ffffff',.2,coat=1);bowl(w,.72)
 for i,(r,c) in enumerate(((1.0,'#0a0a12'),(.74,'#ff2fa0'),(.48,'#0a0a12'))):tor((0,0,.74),r,.05,P(c,.2),sc=(1,1,.5))
 for k,c in((0,'#ff2fa0'),(math.pi,'#0a0a12')):tube([(math.cos(a+k+ph())*(1.05-.1*abs(t-.5)),math.sin(a+k+ph())*(1.0),.85+t*1.6) for t,a in[(i/22,i/22*4.6) for i in range(23)]],.12,P(c,.1),radii=[.2+1.1*math.sin(i/22*math.pi) for i in range(23)])
 grp(lambda:text('A',1.75,P('#0a0a12',.1),(0,0,0),(math.pi/2,0,0),depth=.2,b=.05),(0,-.05,1.08+.06*math.sin(ph()*2)),(0,0,.32*math.sin(ph())))
@orb
def o_park():
 bowl(mat('ow','#ffffff',.25,coat=.6),.72);o=OR();g=mat('og','#c8d0d6',.3)
 for i in range(24):a=i*math.pi/12;cube((math.cos(a)*1.02,math.sin(a)*1.02,.745),(.2 if i%6==0 else .1,.03,.03),o if i%6==0 else g,(0,0,a),b=0)
 def ap():
  for z in(-.26,.26):tube([(-.72+i*.12,0,z+.19*math.sin(i/12*2*math.pi)) for i in range(13)],.155,o)
 grp(ap,(0,-.05,1.78+.05*math.sin(ph()*2)),(0,0,ph()))
 e=grp(lambda:[tor((0,0,0),1.2,.035,mat('ogr','#3a444c',.25,coat=1)),sph((1.2,0,0),.11,o)],(0,0,1.75),(.42,.2,-ph()))
@orb
def o_plink():
 g=gm('#3f9a10','#a8e832',1.4);bowl(g,.7,.22);r=np.random.default_rng(3);pts=[]
 for a,q in zip(r.uniform(0,6.28,1500),r.uniform(0,1,1500)**.5):pts.append((math.cos(a)*q*1.1,math.sin(a)*q*1.1,.68+.2*(1-q*q)))
 grass(pts,gm('#4aa810','#c8f850',1.5),.2,.018,.4)
 def s():
  for i in range(12):shape([(-.15,.74),(.15,.74),(.03,1.12),(-.03,1.12)],.09,P('#ffb010',.1),(0,.03,0),(math.pi/2,i*math.pi/6,0),b=.04)
  sph((0,0,0),.74,mat('osun','#ffcf1c',.05,coat=1,sss=.3,emit=.2,emitcol='#ffb000'),(1,.75,1))
 grp(s,(0,0,2.0),(0,ph()/12*2,0),.86);a=ph();sph((.95*math.cos(a),-.55,1.25+.55*abs(math.sin(a))),.15,P('#ffffff',.05))
@orb
def o_deep():
 bowl(mat('od','#061a4a',.15,coat=1,emit=.3,emitcol='#0a3aa8'),.75,.05);q=.5+.5*math.sin(ph());w=1+.13*q;z=1.75+.12*math.sin(ph()-1);j=mat('oj','#58c8ff',.06,trans=.35,ior=1.1,coat=1,emit=.7,emitcol='#2a9aff');ramp(j,[(0,'#8af8ff'),(.5,'#3a9aff'),(1,'#c8e8ff')],lo=z,hi=z+.8);lathe([(.62*w,-.04),(.7*w,.02),(.64*w,.36),(.42*w,.66),(.18*w,.8),(0,.82)],j,p=(0,-.1,z));tor((0,-.1,z),.67*w,.04,mat('ojr','#c8ffff',.2,emit=3,emitcol='#58f4ff'))
 for i in range(7):a=i/7*6.283;tube([(math.cos(a)*.42+.07*k*math.sin(ph()+i+k),-.1+math.sin(a)*.42,z-k*.25) for k in range(5)],.045,mat('ojt','#8ae8ff',.1,coat=1,emit=1),radii=[1.2,1,.8,.5,.2])
 r=random.Random(4)
 for i in range(16):t=.5+.5*math.sin(ph()+i*1.7);sph((r.uniform(-1.1,1.1),r.uniform(-.4,.6),r.uniform(.95,2.7)),.022+.02*t,mat('ol'+str(i),'#c8ffff',.2,emit=2+5*t,emitcol='#38e0ff'),seg=10)
@orb
def o_blob():
 bowl(mat('ob','#ff9ad4',.06,coat=1,sss=.4),.7)
 for i,(x,z,c) in enumerate(((-.52,1.12,1),(.52,1.12,0),(0,1.98,3))):
  b=abs(math.sin(ph()+i*1.05));sq=1-.1*(1-b)
  def one(c=c):
   k=['#ff4a72','#2aa4f4','#6cc81a','#ffc21c'][c];sph((0,0,0),.52,mat('obl'+k,k,.05,coat=1,sss=.35),seg=48);S=[[(16*math.sin(t)**3/17,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in[j/24*6.283 for j in range(24)]],[(0,1.05),(.38,.42),(.62,-.12),(.55,-.6),(.2,-.88),(-.2,-.88),(-.55,-.6),(-.62,-.12),(-.38,.42)],None,star(1,.5)][c];shape([(p*.25,q*.25) for p,q in S],.05,W(),(0,-.53,.02),b=.03)
  e=grp(one,(x,-.1*(i==2),z+.13*b));e.scale=(1/sq**.5,1/sq**.5,sq)
@orb
def o_bluff():
 bowl(mat('obf','#6a0a3a',.5,sss=.1,coat=.4),.72);tor((0,0,.74),1.05,.05,GO());S=[('#fffaf0',None),('#fffaf0',None),('#fffaf0',None)]
 for i in(-1,0,1):
  def cd(i=i):
   cube((0,0,.62),(.86,.05,1.24),mat('ocd','#fffaf2',.15,coat=1),b=.05)
   shape([(x*.27,y*.27) for x,y in(star(1,.5) if i==0 else [(16*math.sin(t)**3/17,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in[j/24*6.283 for j in range(24)]] if i<0 else [(0,1.05),(.38,.42),(.62,-.12),(.55,-.6),(.2,-.88),(-.2,-.88),(-.55,-.6),(-.62,-.12),(-.38,.42)])],.05,GO() if i==0 else P('#d81e4a',.1) if i<0 else P('#1a2a5a',.1),(0,-.05,.64),b=.03)
  grp(cd,(i*.22,-.1*(1-abs(i))-.02*i,1.0+.04*math.sin(ph()*2)),(0,i*(.36+.06*math.sin(ph())),.0))
 for i in range(5):t=(PH[0]+i/5)%1;sph((.9*math.cos(i*2.4),.4*math.sin(i*2.4)-.3,.9+1.7*t),.035*(1-abs(2*t-1))+.008,mat('osp','#ffe49a',.2,emit=4,emitcol='#ffc040'),seg=10)
@orb
def o_chess():
 s=mat('osd','#f4eee2',.8);bowl(s,.7)
 for i in range(5):tor((0,0,.7),.42+i*.17,.035,s,sc=(1,1,.7))
 m=mat('okn','#ffffff',.08,coat=1,sss=.3,irid=360);grp(lambda:N_('w'),(0,0,.72),(0,0,ph()),.86)
 r=random.Random(5)
 for i in range(6):
  t=(PH[0]+i/6)%1;a=i*2.2+t*2;shape([(math.sin(q)*l*.16,math.cos(q)*l*.16) for q,l in((0,1.2),(.35,.55),(.9,1.1),(1.35,.45),(2.0,.8),(2.7,.35),(3.14,.5),(3.58,.35),(4.28,.8),(4.93,.45),(5.38,1.1),(5.93,.55))],.015,P('#f0481c',.35,sss=.2),(math.cos(a)*.95,math.sin(a)*.6-.2,2.75-1.9*t),(1.2+math.sin(a),a,0),b=.01)
TINT=dict(reel=('#d8f8ff','#0aa8e0'),spell=('#ffffff','#ffffff'),park=('#ffffff','#ffffff'),plink=('#e4f8ff','#58c0ff'),deep=('#8ac8ff','#0a2a7a'),blob=('#ffeaf6','#ffc0e4'),bluff=('#ffe0ea','#7a1a44'),chess=('#fffaf0','#ffffff'))
def scene(k):
 reset();studio(1.15);area((-1.2,-3.2,4.6),(0,0,1.4),1.6,48,'#ffffff');area((1.8,-2.6,2.2),(0,0,1.6),1.4,22,'#ffffff');cam((0,-20,7.2),(0,0,1.7),ortho=3.62);bpy.context.scene.cycles.film_transparent_glass=True;O[k]();g=mat('orb',TINT[k][0],.0,trans=1,ior=1.035,coat=1,spec=1);sph(C,R,g,seg=96).visible_shadow=False
 # a painted-in back wall of colour, so every orb has its own weather
 b=mat('back',TINT[k][1],1,emit=.55,emitcol=TINT[k][1],alpha=.62 if k in('deep','bluff') else .34);o=sph(C,R-.05,b,seg=64);o.visible_shadow=False;bpy.context.view_layer.objects.active=o
 md=o.modifiers.new('h','BOOLEAN') if 0 else None
 import bmesh
 bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if (o.matrix_world@v.co).y<.15],context='VERTS');bm.to_mesh(o.data);bm.free()
def smooth(im):
 'the thin parts of the glass come out grainy: soften colour and cover there, and trim to a clean circle'
 from PIL import Image,ImageFilter,ImageDraw
 a=np.asarray(im).astype(float);b=np.asarray(im.filter(ImageFilter.GaussianBlur(im.width/110))).astype(float);al=np.asarray(im.getchannel('A').filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(im.width/140))).astype(float);k=np.clip((200-al)/70,0,1)[...,None];o=a*(1-k)+b*k;w=im.width;m=Image.new('L',(w*4,w*4),0);r=w*4*R/3.62;ImageDraw.Draw(m).ellipse([w*2-r,w*2-r,w*2+r,w*2+r],fill=255);o[...,3]=np.minimum(o[...,3],np.asarray(m.resize((w,w),Image.LANCZOS)));return Image.fromarray(o.clip(0,255).astype('uint8'))
if __name__=='__main__':
 for d in('raw/o','out/o'):os.makedirs(d,exist_ok=True)
 a=sys.argv[1:];t=a and a[0]=='test'
 for k in(a[1:] if t else a) or list(O):
  try:
   if t:PH[0]=.1;scene(k);render('t/o-'+k,300,300,24);from PIL import Image;f='/tmp/art/out/t/o-'+k+'.webp';smooth(Image.open(f).convert('RGBA')).save(f);continue
   PH[0]=0;ims=[smooth(i) for i in frames(k,lambda:scene(k),n=18,w=400,h=400,spp=16)];savean('o/'+k,ims,110,76);from PIL import Image
   savean('o/'+k+'-s',[i.resize((190,190),Image.LANCZOS) for i in ims],110,70);ims[0].save('/tmp/art/out/o/'+k+'-0.webp','WEBP',quality=88,method=6)
  except Exception as e:
   import traceback;print('FAIL',k,e);traceback.print_exc()

from kit import *
# picture units match the site's drawing: 100 wide = 5 units, feet at 0. Frame: x -10..110, y -30..110
def X(x):return(x-50)/20
def Z(y):return(104-y)/20
HZ=Z(28);HR=1.3
def meld(objs,m,vox=.045,it=12):
 bpy.ops.object.select_all(action='DESELECT');dg=None
 out=[]
 for o in objs:
  bpy.context.view_layer.objects.active=o;o.select_set(True)
 bpy.ops.object.convert(target='MESH');bpy.ops.object.join();o=bpy.context.object
 r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;r.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.factor=.5;s.iterations=it
 o.data.materials.clear();o.data.materials.append(m);return o
PH=[0.0] # where we are in a loop, 0 to 1. Moving things read it.
def ph():return PH[0]*2*math.pi
def body(m,pose='',hm=None):
 h=sph((0,0,HZ),HR,hm or m,(1,.98,.98),seg=96);h.name='head'
 t=lathe([(0,0),(.9,0),(1.18,.05),(1.3,.3),(1.34,.8),(1.3,1.3),(1.12,1.78),(.8,2.14),(.4,2.32),(0,2.36)]);t.scale=(1,.86,1);o=[t]
 for s in(-1,1):
  p=[(s*.35,0,2.02),(s*.85,-.02,1.95),(s*1.32,-.08,1.6),(s*1.58,-.16,1.05),(s*1.6,-.2,.72)] if pose!='yay' else [(s*.4,0,1.6),(s*.9,-.02,1.75),(s*1.4,-.08,2.0),(s*1.72,-.12,2.5),(s*1.82,-.14,2.95)]
  o.append(tube(p,.33));o.append(sph(p[-1],.36))
 q=meld(o,m,it=40)
 if m.get('glass'):q.visible_shadow=False
 return[h,q]
def studio(k=1):
 world('#cfeaff','#ffffff','#dff2fb',.55,low='#8fc4de')
 area((-1.0,-4.6,9.6),(0,0,3.4),10,620*k,'#ffffff',4.2);area((-7,-1.0,3),(0,0,2),1.4,200*k,'#ffffff',6);area((7.5,1.2,3),(0,0,2),2.2,330*k,'#e4f6ff',6)
 area((0,5,5),(0,0,2.4),4,300*k,'#ffffff',1.2);area((0,-2.5,-5),(0,0,1.5),7,240*k,'#ffffff',2.4)
def camera():cam((0,-20,Z(40)),(0,0,Z(40)),ortho=7)
def gel(name,a,b,c,d,**k):
 """a deep, b main, c bright, d glow: lit through from below, head and body alike"""
 k.pop('z',0);m=mat('g2'+name,b,k.pop('rough',.07),coat=1,sss=k.pop('sss',.3),**k)
 return ramp(m,[(0,d),(.05,c),(.2,b),(.34,a),(.45,b),(.5,d),(.56,c),(.68,b),(.8,b),(1,c)],lo=0,hi=5.1)
def calm(im):
 # glass comes out of the renderer with speckled edges: settle the see-through part only
 from PIL import Image,ImageFilter
 if not bpy.context.scene.cycles.film_transparent_glass:return im
 import numpy as np
 a=im.getchannel('A');s=np.asarray(a.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.2))).astype(float);o=np.asarray(a).astype(float);w=np.asarray(a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MedianFilter(5))).astype(float);k=(o>12)&(o<225)&(w>6);o[k]=s[k];im.putalpha(Image.fromarray(o.clip(0,255).astype('uint8')));return im
CALM.append(calm)
def frames(name,build,n=16,w=300,h=350,spp=20,ms=80,q=78):
 """an animated picture: build() once for every step of the loop"""
 from PIL import Image
 ims=[];t0=time.time()
 for i in range(n):
  PH[0]=i/n;build();s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=spp;s.cycles.max_bounces=8;s.render.film_transparent=True;f=f'/tmp/art/raw/f{os.getpid()}.png';s.render.filepath=f;bpy.ops.render.render(write_still=True);ims.append(calm(Image.open(f).convert('RGBA')))
 PH[0]=0.0
 return ims
def savean(name,ims,ms=80,q=78):
 o=f'/tmp/art/out/{name}.webp';os.makedirs(os.path.dirname(o),exist_ok=True);ims[0].save(o,'WEBP',save_all=True,append_images=ims[1:],duration=ms,loop=0,quality=q,method=5,alpha_quality=80);print(name,len(ims),os.path.getsize(o)//1024,'KB',flush=True)

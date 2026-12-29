from cast import *
import numpy as np
def mesh(v,f,m,p=(0,0,0),smooth=True):
 me=bpy.data.meshes.new('m');me.from_pydata([tuple(map(float,q)) for q in v],[],[tuple(int(i) for i in q) for q in f]);o=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(o);o.location=p;return fin(o,m,smooth)
def land(fn,x0,x1,y0,y1,n,m):
 xs=np.linspace(x0,x1,n);ys=np.linspace(y0,y1,n);v=[(x,y,fn(x,y)) for y in ys for x in xs];f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)];return mesh(v,f,m)
def grass(pts,m,h=.35,w=.03,lean=.25,seed=0):
 """pts: list of (x,y,z). one mesh of tapered blades"""
 r=np.random.default_rng(seed);P_=np.asarray(pts,float);N=len(P_);a=r.uniform(0,6.283,N);H_=h*r.uniform(.55,1.25,N);lx=np.cos(a+1.3)*lean*H_+lean*.35*H_;ly=np.sin(a+1.3)*lean*H_;dx=np.cos(a)*w;dy=np.sin(a)*w
 v=np.zeros((N*5,3));v[0::5]=P_+np.c_[-dx,-dy,np.zeros(N)];v[1::5]=P_+np.c_[dx,dy,np.zeros(N)];v[2::5]=P_+np.c_[-dx*.7+lx*.35,-dy*.7+ly*.35,H_*.55];v[3::5]=P_+np.c_[dx*.7+lx*.35,dy*.7+ly*.35,H_*.55];v[4::5]=P_+np.c_[lx,ly,H_]
 i=np.arange(N)*5;me=bpy.data.meshes.new('g');f=[];
 for k in i:f+=[(k,k+1,k+3,k+2),(k+2,k+3,k+4)]
 me.from_pydata(v.tolist(),[],f);o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
def gm(c1='#3f9a10',c2='#a8e832',sc=1.2):
 m=mat('grass'+c1+c2,c1,.42,sss=.25,coat=.2);return noisecol(m,c1,c2,sc,3,.3,.7)
def bubble(p,r,tint='#e8fbff'):
 m=mat('bub'+tint,tint,.0,trans=1,ior=1.03,coat=1,irid=430);return sph(p,r,m,seg=56)
def cloud(p,s=1,seed=0,m=None,flat=.55,n=46):
 r=random.Random(seed);m=m or mat('cloud','#ffffff',1,emit=.36);bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=14,radius=1);b=bpy.context.object;fin(b,m);me=b.data;bpy.data.objects.remove(b)
 for i in range(n):
  t=r.uniform(-1,1);h=(1-abs(t)**2.2);q=r.uniform(.28,.62)*(.5+.65*h)*s;u=r.random()**.7
  o=bpy.data.objects.new('c',me);bpy.context.collection.objects.link(o);o.location=(p[0]+t*2.1*s,p[1]+r.uniform(-.7,.7)*s*h,p[2]+u*h*1.35*s*(.7+.5*math.sin(t*5+seed))+q*.4);o.scale=(q*1.08,q,q*.92)
def tower(p,w,d,h,g=None,round_=True,cap=None):
 g=g or mat('tw','#8fd8f8',.06,metal=.55,coat=1)
 o=lathe([(w,0),(w*.98,h*.7),(w*.72,h*.93),(w*.2,h),(0,h*1.005)],g,p=p,steps=48) if round_ else cube((p[0],p[1],p[2]+h/2),(w*2,d*2,h),g,b=w*.25)
 n=int(h/.55)
 for i in range(1,n):
  z=i*.55;q=w*(1.0 if z<h*.7 else max(.2,1-(z-h*.7)/(h*.3)*.5))
  if round_ and z<h*.86:tor((p[0],p[1],p[2]+z),q*.995,.025,W())
 return o
def turbine(p,h=4,s=1,rot=.3):
 w=W();lathe([(.12*s,0),(.06*s,h)],w,p=p,sub=False);c=(p[0],p[1]-.12*s,p[2]+h);sph(c,.14*s,w)
 for i in range(3):a=rot+i*2*math.pi/3;shape([(0,-.06*s),(.3*s,-.13*s),(1.5*s,-.02*s),(1.5*s,.02*s),(0,.05*s)],.02,w,c,(math.pi/2,a,0),b=.012)
def tree(p,s=1,c1='#2f8a14',c2='#a4e23a',seed=0,n=22):
 r=random.Random(seed);tube([(p[0],p[1],p[2]),(p[0]+.05*s,p[1],p[2]+.5*s),(p[0],p[1],p[2]+1.1*s)],.1*s,mat('bark','#8a5a34',.8),radii=[1.5,1,.7]);m=gm(c1,c2,3/s)
 for i in range(n):a=r.uniform(0,6.28);e=r.uniform(-.5,1.2);R=.55*s;sph((p[0]+math.cos(a)*math.cos(e)*R,p[1]+math.sin(a)*math.cos(e)*R,p[2]+1.5*s+math.sin(e)*R),r.uniform(.28,.42)*s,m,seg=16)
def water(z,m=None,x0=-40,x1=40,y0=-15,y1=80,n=220,amp=.05,fn=None,col='#0a8ac8'):
 m=m or mat('water'+col,col,.04,coat=1,spec=.9,trans=.25,ior=1.33);r=random.Random(3);k=[(r.uniform(.4,2.6),r.uniform(0,6.28),r.uniform(0,6.28)) for _ in range(16)]
 return land(lambda x,y:z+amp*sum(math.sin((x*math.cos(a)+y*math.sin(a))*f+ph)/(.6+f) for f,a,ph in k)*.6,x0,x1,y0,y1,n,m)
def rockbase(r,d,m=None,seed=0,top='#5ab81a'):
 """the underside of a floating island"""
 rr=random.Random(seed);m=m or noisecol(mat('rk'+str(seed),'#8a6a4a',.85),'#6a4a34','#c09a70',2.2,6,.3,.7,bump=.4);b=[(0,0,-.35,r*1.15)]
 for i in range(16):a=rr.uniform(0,6.28);q=rr.uniform(.2,.8)*r;b.append((math.cos(a)*q,math.sin(a)*q,-.35-rr.uniform(.0,1)*d*(1-q/r*.8),rr.uniform(.5,.85)*r*.62))
 b.append((0,0,-d*.95,r*.42));o=mb(b,m,res=.12);bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.convert(target='MESH');o=bpy.context.object
 for v in o.data.vertices:v.co.z=min(v.co.z,-.3)
 return o
def disc(r,h,m,z=0,b=.08):return cyl((0,0,z-h/2),r,h,m,b=b,v=96)
def onring(r,n,seed=0,inner=0):
 q=np.random.default_rng(seed);a=q.uniform(0,6.283,n);t=np.sqrt(q.uniform((inner/r)**2,1,n))*r;return np.c_[np.cos(a)*t,np.sin(a)*t,np.zeros(n)]
def coral(p,s,c,seed=0,n=7):
 r=random.Random(seed);m=mat('cor'+c,c,.4,sss=.2,coat=.4)
 for i in range(n):
  a=i/n*6.28;q=r.uniform(.25,.5)*s;h=r.uniform(.6,1.2)*s;tube([p,(p[0]+math.cos(a)*q*.5,p[1]+math.sin(a)*q*.5,p[2]+h*.5),(p[0]+math.cos(a)*q*1.2,p[1]+math.sin(a)*q,p[2]+h)],.085*s,m,radii=[1.3,1,.8]);sph((p[0]+math.cos(a)*q*1.2,p[1]+math.sin(a)*q,p[2]+h),.1*s,m,seg=14)
def fishlet(p,s,c,flip=1,rz=0):
 m=mat('fl'+c,c,.15,coat=1,sss=.2);sph(p,.3*s,m,(1.45,.6,.9));shape([(0,0),(.4*s*flip,.32*s),(.28*s*flip,0),(.4*s*flip,-.32*s)],.05*s,m,(p[0]+.32*s*flip,p[1],p[2]),b=.02);sph((p[0]-.24*s*flip,p[1]-.15*s,p[2]+.06*s),.07*s,W(),seg=14);sph((p[0]-.26*s*flip,p[1]-.2*s,p[2]+.06*s),.04*s,K(),seg=14)
 shape([(-.12*s,0),(.0,.24*s),(.16*s*flip,.05*s)],.03*s,m,(p[0],p[1],p[2]+.22*s),b=.015)
def hotair(p,s,cs=('#ff5a3c','#ffffff','#ffc020')):
 n=12
 for i in range(n):
  o=lathe([(.22*s,-1.0*s),(.7*s,-.45*s),(1.0*s,.25*s),(.78*s,.85*s),(0,1.1*s)],P(cs[i%len(cs)],.3),steps=6);o.modifiers['s'].angle=2*math.pi/n;o.rotation_euler=(0,0,i*2*math.pi/n);o.location=p
 cube((p[0],p[1],p[2]-1.55*s),(.34*s,.34*s,.28*s),mat('bsk','#a8682c',.8),b=.04*s)
 for a in(-1,1):tube([(p[0]+a*.15*s,p[1],p[2]-1.42*s),(p[0]+a*.21*s,p[1],p[2]-1.0*s)],.012*s,K())

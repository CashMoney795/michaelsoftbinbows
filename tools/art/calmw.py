# Calm worlds: open space in the middle, the detail kept low and to the sides. One hue each.
from skies import *
from bits2 import *
E={}
def ew(f):E[f.__name__[2:]]=f;return f
def dune(m,f,x0=-60,x1=60,y0=-16,y1=90,n=200):land(f,x0,x1,y0,y1,n,m)
@ew
def e_lobby():
 world('#1a86e0','#8fdcff','#f0fcff',1.0);sun((.8,.0,-.8),4.0,'#fff4d8',.04);common((0,-14,3.6),(0,20,4.9),26)
 fn=lambda x,y:-3.0+4.6*math.exp(-(((x+25)/15)**2+((y-24)/16)**2))+3.4*math.exp(-(((x-27)/13)**2+((y-30)/18)**2))+.02*y+1.1*math.exp(-((y+9)/5)**2)*(.35+.65*(abs(x)/13)**1.6)
 land(fn,-60,60,-14,90,220,gm('#3a9a0c','#b4ee38',.35));grass(blades(fn,120000,-26,26,-13.5,34,1,lambda x,y:fn(x,y)>-1.9),gm('#4aa810','#c8f850',.7),.26,.018,.35);water(-2.0,col='#20b4ec',n=170,amp=.025)
 for x,y,h,w in((17.5,58,15,2.3),(21.5,62,21,2.7),(25.8,58,12,2.0)):tower((x,y,-1),w,w,h)
 for x,y,h,s in((-21,30,8,2.3),(-27,42,9,2.6)):turbine((x,y,fn(x,y)),h,s,x)
 for i,(x,y,z,s) in enumerate(((-26,70,17,4.2),(22,80,25,4.6),(4,90,15,3.2))):cloud((x,y,z),s,i)
@ew
def e_reel():
 world('#0a5ac0','#1aa4e4','#9af0fa',.95,low='#d8f8f0');sun((.7,.5,0),2.1,'#e0fcff',.1);area((0,0,24),(0,10,0),20,5000,'#f4fdff');common((0,-14,4.2),(0,20,5.4),28)
 fn=lambda x,y:-2.3+.35*math.sin(x*.22+y*.3)+.018*abs(x)**1.75+.03*max(0,y);land(fn,-60,60,-14,70,200,mat('sd','#f6e8c8',.8))
 for i,(x,y,s,c) in enumerate(((-13,6,4.2,'#ff8ab4'),(-16,9,5.2,'#38d4cc'),(13.5,7,4.6,'#ff8ab4'),(17,10,5.4,'#ffc04a'),(-10.5,3,2.0,'#ffffff'),(10.8,3.5,2.2,'#38d4cc'))):coral((x,y,fn(x,y)-.2),s,c,i,11)
 for x,y,s in((-12,2,1.0),(12.5,1.5,1.2),(-15,3,1.5)):sph((x,y,fn(x,y)+.2*s),s,mat('peb','#e8f4f4',.4),(1.3,1,.65))
 for x,y,z,r in((-9,2,6.5,.7),(-10,4,8.6,.42),(10.5,3,7.6,.55)):bubble((x,y,z),r)
@ew
def e_park():
 world('#ffffff','#ffffff','#f4f7f9',.85,low='#e4eaee');area((-14,-6,20),(0,12,0),14,4200,'#ffffff');sun((.6,.35,.5),1.6,'#ffffff',.2);common((0,-14,4.6),(0,20,4.4),28)
 w=mat('fl','#f7f9fa',.16,coat=.7);cube((0,20,-2.9),(140,120,1),w,b=0);o=OR();g=mat('gy','#d4dbe0',.3);k=mat('dg','#3a444c',.25,coat=1)
 for i,(R_,m,h) in enumerate(((13.5,g,3.4),(15.6,o,2.4),(17.4,mat('wh','#ffffff',.2,coat=1),4.6),(20.4,g,2.4))):
  a=[(math.cos(t)*R_,14+i*1.6,-2.4+math.sin(t)*R_) for t in[j/60*math.pi for j in range(61)]];n=lathe([(R_-.7,-h/2),(R_+.7,-h/2),(R_+.7,h/2),(R_-.7,h/2),(R_-.7,-h/2)],m,p=(0,14+i*2.4,-2.6),sub=False);n.rotation_euler=(math.pi/2,0,0)
 for i in range(5):tube([(-40,2+i*.55,-2.34),(-11-i*.5,2+i*.55,-2.34),(-9-i*.5,3+i*.55,-2.34),(-7-i*.4,7+i*.6,-2.34),(-7-i*.4,60,-2.34)],.1,o if i in(1,2) else k if i==4 else g)
 for i in range(9):cube((12.5+i*1.1,3+i*.15,-2.38),(.12,1.7 if i%4==0 else .8,.05),o if i%4==0 else k,b=0)
@ew
def e_plink():
 world('#1a90ec','#8fe0ff','#fffbe4',1.0);sun((.75,0,-.7),4.2,'#fff0c4',.04);common((0,-14,3.2),(0,20,5.4),27)
 fn=lambda x,y:-3.2+3.1*math.exp(-(((x-2)/30)**2+((y-22)/14)**2))+.6*math.exp(-((y+10)/5)**2)*(abs(x)/13)**1.5;land(fn,-60,60,-14,60,200,gm('#46a80e','#c4f23c',.35));grass(blades(fn,120000,-26,26,-13.5,26),gm('#4fb010','#d0fa50',.7),.24,.018,.35)
 for i,(x,y,z,s) in enumerate(((-20,60,18,3.6),(20,70,14,3.4))):cloud((x,y,z),s,i)
@ew
def e_blob():
 world('#ffffff','#ffe4f4','#ffd0ec',.85,low='#ffb8e0');area((-10,-8,18),(0,12,2),12,3600,'#ffffff');area((14,-6,10),(0,10,2),8,700,'#fff0fa');common((0,-14,4.4),(0,20,4.8),28);cube((0,20,-3.0),(140,120,1),mat('pf','#ffc4e6',.1,coat=1),b=0)
 for x,y,r,c in((-14.5,8,4.6,'#ff5ab4'),(-9.6,4,1.7,'#ffffff'),(-17.5,3,2.6,'#ffd0ee'),(15,9,5.2,'#ff9ad8'),(10.4,4,1.4,'#ff5ab4'),(17.4,3.4,2.6,'#ffffff'),(-7.6,2.6,.7,'#ff9ad8'),(8.6,2.4,.6,'#ffffff')):sph((x,y,-2.5+r),r,mat('b'+c,c,.05,coat=1,sss=.4),seg=80)
@ew
def e_bluff():
 world('#1c0212','#2a0418','#3a0a22',.5);common((0,-14,4.4),(0,20,5.2),28);cube((0,20,-3.0),(140,120,1),mat('bf','#3a0a1e',.12,coat=1),b=0);m=mat('cv','#a0103c',.55,sss=.1,coat=.15)
 for s in(-1,1):
  n=70;V=[];F=[]
  for j in range(24):
   for i in range(n):
    u=i/(n-1);v=j/23;z=20-v*23;gather=1-.52*math.exp(-((z-3.2)/3.6)**2);x=s*(24-(24-9.8)*u*gather);V.append((x,12+.75*math.sin(u*50)*(1-.3*gather),z))
  for j in range(23):
   for i in range(n-1):F.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
  mesh(V,F,m);tor((s*17.6,11.4,3.2),4.6,.26,GO(),(0,0,0),(1,.3,1))
 n=240;V=[(-40+80*i/(n-1),24+.55*math.sin(i*.62),z) for z in(24,-3) for i in range(n)];mesh(V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],mat('bk','#7a0c34',.6,sss=.1));area((0,2,22),(0,24,4),9,5200,'#ff9a90');area((-13,-7,17),(-10,10,3),4,2600,'#ffd0a0');area((13,-7,17),(10,10,3),4,2600,'#ffd0a0');area((0,4,20),(0,16,-3),3,2600,'#ffe4c0')
@ew
def e_chess():
 world('#dff0f4','#f4f8f4','#fff4e0',.8,low='#d8d0c0');sun((1.28,.0,-1.0),2.3,'#fff0d8',.12);common((0,-14,5.2),(0,20,3.6),28);st=[(-12,6,2.3),(12.6,4.5,1.7),(15.6,9,2.6)]
 def fn(x,y):
  d=min(math.hypot(x-a,(y-b))-r for a,b,r in st);return -2.6+(.11*math.sin(d*4.4) if d<4.4 else .11*math.sin(y*4.4))
 cube((0,70,-3.1),(260,110,1),mat('fog','#eef2ec',1),b=0);land(fn,-34,34,-13,30,520,mat('rk','#e6dcc6',.9))
 for i,(a,b,r) in enumerate(st):
  o=mb([(a,b,-2.4,r*1.15),(a+.4*r,b+.1,-2.2,r*.8),(a-.35*r,b,-1.9,r*.7)],mat('stn','#5a6a70',.5,coat=.35),.14);[sph((a-.5*r+j*.16*r,b-.55*r,-2.4+r*(.62+.05*math.sin(j*2))),.2*r,gm('#5a9a1c','#a8d84a',2),(1.2,.8,.5)) for j in range(5)]
 for x,h,w,c in((-30,13,22,'#c4dce0'),(6,9,26,'#d4e6e8'),(34,15,24,'#bcd6dc')):lathe([(w*1.25,-1),(w,.6),(w*.55,h*.5),(w*.2,h*.9),(0,h)],ramp(mat('mt'+c,c,1),[(0,'#f2f4ee'),(.3,c),(1,c)],lo=-3,hi=12),p=(x,86,-3))
if __name__=='__main__':
 for d in('raw/e','out/e'):os.makedirs(d,exist_ok=True)
 a=sys.argv[1:];t=a and a[0]=='test'
 for k in(a[1:] if t else a) or list(E):
  try:
   reset();E[k]();bpy.context.scene.view_settings.view_transform='Standard'
   render(('t/e-' if t else 'e/')+k,*( (480,270,8) if t else (1600,900,30)),clear=False,q=84)
  except Exception as e:
   import traceback;print('FAIL',k,e);traceback.print_exc()

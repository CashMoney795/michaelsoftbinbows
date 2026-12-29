from props import *
# Each game is a floating island in its own flavour of the 2000s.
def icam():cam((0,-24,11.5),(0,0,1.25),ortho=10)
def istudio(top='#4ab0f0',low='#a8d8a0'):
 world(top,'#eaf8ff','#ffffff',.75,low=low);sun((.62,.05,-.7),3.6,'#fff2d8',.04);area((-6,-8,8),(0,0,1),4,420);area((5,3,5),(0,0,1),4,260,'#d8f0ff')
def bricktext(t,p,s,m,rot=0,tilt=.12):return text(t,s,m,p,(math.pi/2-tilt,0,rot),depth=.16,b=.05)
def reel():
 istudio('#38b8e8');rockbase(3.0,2.2,noisecol(mat('rs2','#d8b078',.85),'#b88a50','#f4dca8',2,6,bump=.35),1);disc(3.05,.4,noisecol(mat('sandt','#f4dca8',.8),'#e4c080','#fff0cc',2,4,bump=.15))
 g=mat('dome','#c8f6ff',.0,trans=1,ior=1.03,coat=1);w=mat('wat','#28c0f0',.03,trans=.8,ior=1.08,coat=1);sph((-.35,.35,.1),2.15,w,(1,1,.62));sph((-.35,.35,.05),2.4,g,(1,1,.95));tor((-.35,.35,.05),2.42,.15,W());tor((-.35,.35,.2),2.4,.07,GO())
 for i,(x,y,z,s,c,f) in enumerate(((-1.1,-1.0,.75,1.5,'#ff7a1e',1),(.5,-1.1,.95,1.2,'#8a4ae0',-1),(-.2,-.6,1.35,1.0,'#58c81e',1))):fishlet((x,y-.4,z),s,c,f)
 coral((-1.5,.6,.0),1.6,'#ff5a7a',1,9);coral((.9,.9,0),1.5,'#ffb020',2,8);coral((-.3,1.2,0),1.7,'#c06bff',3,8)
 for (x,y,z,s,r,c) in((1.95,-1.55,.52,.95,.35,'#ffffff'),(2.5,-.55,.42,.75,-.3,'#ff4a5a'),(1.15,-2.2,.38,.7,.1,'#ffd21c')):
  cube((x,y,z),(s,s,s),P(c,.12),(0,0,r),b=.13*s)
  for a,b_ in((-.2,-.2),(.2,.2),(0,0)):q=Vector((a*s,-.5*s,b_*s));q.rotate(__import__('mathutils').Euler((0,0,r)));sph((x+q.x,y+q.y,z+q.z),.085*s,P('#0670b8') if c!='#ff4a5a' else W(),(1,1,1),seg=14)
 for i in range(3):cube((-1.55+i*.42,-2.35+.1*i,.62),(.72,.05,1.0),P(['#ffffff','#38c8f0','#ffb020'][i],.15),(-.25,.1*i-.1,.25-.2*i),b=.08)
 for i in range(12):bubble((-.35+1.3*math.sin(i*2.4),.2,1.2+.2*i),.07+.05*(i%3))
def spell():
 world('#ff5ab0','#fff0fa','#ffffff',.7,low='#8aff4a');sun((.62,.05,-.7),3.2,'#ffffff',.04);area((-6,-6,7),(0,0,1),4,500,'#ffc8ec');area((6,3,5),(0,0,1),4,500,'#d8ffb0');k=mat('mk','#0a0a12',.12,coat=1)
 disc(3.05,.5,k,b=.16);tor((0,0,-.12),3.08,.07,mat('nk','#ff2fa0',emit=3));tor((0,0,-.36),3.08,.05,mat('nl','#8aff2a',emit=3));rockbase(2.9,1.8,mat('mk2','#15151f',.2,coat=1),2);disc(2.75,.03,W(),z=.03,b=.01)
 for j,c in enumerate(('#ff2fa0','#8ae010','#28c8ff','#ffb000')): # splats and ribbons
  a=j*1.5+.6;mb([(math.cos(a)*1.7+random.Random(j*9+i).uniform(-.5,.5),math.sin(a)*1.5+random.Random(j*7+i).uniform(-.4,.4),.05,random.Random(i+j).uniform(.25,.5)) for i in range(9)],mat('spl'+c,c,.1,coat=1),res=.07).scale=(1,1,.35)
 for j,(c,s) in enumerate((('#ff2fa0',1),('#8ae010',-1),('#28c8ff',1))):tube([((.35+a*.17)*math.cos(a*.62+j*2.1)*s,1.4+.15*j,2.0+(.35+a*.13)*math.sin(a*.62+j*2.1)) for a in range(17)],.16,P(c),radii=[.3+.75*i/16 for i in range(17)])
 for s in(-1,1):
  for z,h in((.95,1.7),(2.35,1.1)):
   cube((s*2.05,.55,z),(1.2,1.0,h),k,(0,0,-s*.25),b=.1);cyl((s*2.05-s*.13*0-.12*s*-1*0,.0,z),.4 if h>1.2 else .3,.12,mat('spg','#3a3a4c',.25,metal=.6),(math.pi/2,0,-s*.25));sph((s*2.05,-.03,z),.2,P('#ff2fa0' if s<0 else '#8ae010'),(1,.6,1))
 for i,(c,q,h) in enumerate(zip('WORD',('#ff2fa0','#ffffff','#8ae010','#ffffff'),(.0,.25,.05,.3))):
  x=-1.65+i*1.1;cube((x,-1.35,.62+h),(1.0,.55,1.0),P(q,.12),(0,(-.1,.08,-.06,.1)[i],0),b=.16);text(c,.86,k if q=='#ffffff' else W(),(x,-1.66,.62+h),(math.pi/2,(-.1,.08,-.06,.1)[i],0),depth=.05,b=.02,font=FB)
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def park():
 world('#a8c8dc','#ffffff','#ffffff',.85,low='#d8dcdf');sun((.72,.05,-.9),4,'#fff0dc',.02);area((-6,-8,8),(0,0,1),4,300);w=mat('cw','#f4f5f6',.45);o=OR();g=mat('cg','#8a949c',.4)
 cube((0,0,-.3),(5.4,4.6,.6),w,b=.12);cube((0,0,-.85),(4.4,3.7,.6),g,b=.1);cube((0,0,-1.45),(3.2,2.6,.7),w,b=.1);cube((0,0,-2.0),(1.6,1.4,.5),o,b=.1);random.seed(5)
 for i in range(6):
  for j in range(3):
   if i in(2,3) and j<2:continue
   h=random.uniform(.5,2.7)*(1.25 if j==2 else .75);x=-2.15+i*.86;y=-.55+j*.95;cube((x,y,h/2),(.68,.72,h),w,b=.05)
   if (i+j)%3==0:cube((x,y-.37,h*.5),(.16,.02,h*.86),o,b=0);cube((x,y,h+.02),(.68,.72,.06),o,b=.01)
   else:
    for q in range(int(h/.28)):cube((x,y-.37,.2+q*.28),(.46,.02,.08),g,b=0)
 cube((0,-1.0,.012),(1.1,2.6,.02),mat('rd','#5a646c',.6),b=0)
 for i in range(4):cube((0,-2.0+i*.6,.03),(.09,.34,.02),w,b=0)
 a=[(-.75,0),(.0,.95),(.75,0),(.32,0),(.32,-1.15),(-.32,-1.15),(-.32,0)];shape(a,.32,o,(0,.55,1.95),(math.pi/2-.1,0,0),b=.06);bricktext('?',(1.65,-1.7,.82),1.9,o,-.2);bricktext('42',(-1.55,-1.75,.62),1.25,w,.2);bricktext('42',(-1.55,-1.7,.6),1.27,o,.2)
 for s in(-1,1):tube([(s*2.5,-2.1,0),(s*2.5,-2.1,1.0)],.04,g);cube((s*2.5,-2.1,1.15),(.5,.06,.36),o,b=.03)
 tor((.2,.8,1.95),2.7,.045,o,(1.15,.2,0))
def plink():
 istudio('#48b8f8');rockbase(3.0,2.2,None,4);m=gm('#4aa810','#c8f850',.9);disc(3.05,.45,m,b=.2);grass(onring(3.0,9000,2),m,.2,.015,.4);y=P('#ffc21c',.1);w=W()
 cube((0,.7,2.35),(3.7,.3,4.1),mat('pbd','#5ad0ff',.04,trans=.55,ior=1.05,coat=1),b=.14)
 for s in(-1,1):cube((s*1.95,.7,2.35),(.28,.5,4.4),w,b=.1)
 cube((0,.7,4.5),(4.3,.55,.36),w,b=.12);random.seed(1);cs=['#1e9cf0','#ffb200','#1e9cf0','#6cc628','#ff5a8a']
 for r in range(6):
  for c in range(6 - r%2):sph((-1.45+c*.58+(r%2)*.29,.42,1.0+r*.55),.17,P(cs[(r*3+c*2)%5],.06),seg=24)
 for i in range(14): # the sun on top
  a=i/14*6.283;shape([(-.16,.62),(.16,.62),(0,1.1)],.1,P('#ff9a10',.12),(0,.65,4.95),(math.pi/2,a,0),b=.03)
 sph((0,.6,4.95),.66,y,(1,.55,1));face((0,.2,5.0),.85,'yay',gap=.32);lathe([(.42,0),(.52,.5),(.55,.55)],P('#6cc628'),p=(1.55,-1.5,0));tor((1.55,-1.5,.55),.55,.07,w)
 for x,yy,z,r in((1.45,-1.55,.62,.24),(1.72,-1.4,.6,.2),(-1.7,-1.6,.26,.26),(-.7,-2.1,.2,.2),(.3,-1.85,.24,.24)):sph((x,yy,z),r,W(),seg=30)
 lathe([(.34,0),(.36,.9),(.44,1.0),(.42,1.08)],P('#ff5a3c'),p=(-1.95,-.6,.5)).rotation_euler=(.2,.75,0);sph((-1.95,-.6,.45),.45,w)
 for i,(x,yy) in enumerate(((2.45,.9),(-2.5,.7))):tree((x,yy,0),.9,seed=i)
def deep():
 world('#0a3a6a','#8ae0ff','#e0faff',.7,low='#04143a');sun((.5,.05,-.6),3,'#e0faff',.05);area((-6,-8,8),(0,0,1),4,350);w=mat('dwat','#0a5ac8',.02,trans=.92,ior=1.06,coat=1);ramp(w,[(0,'#020a3a'),(.45,'#0a4ac0'),(1,'#5af0ff')],lo=-2.9,hi=1.2)
 cube((0,0,-.8),(5.2,3.6,4.0),w,b=.35);land(lambda x,y:1.22+.05*math.sin(x*3+y*2),-2.45,2.45,-1.65,1.65,40,mat('top','#4ae0f8',.05,coat=1));n=mat('nv','#0a1240',.5)
 for i in range(7):cyl((-2+i*.66,1.0,-2.55),.45+.15*(i%3),.5+.35*(i%2),n,r2=.15,b=.03)
 y=P('#ffc21c',.1);sph((-.35,-1.2,-.25),.85,y,(1.45,.8,.85));cyl((-.35,-1.2,.55),.34,.5,y);sph((-.35,-1.2,.8),.34,y,(1,1,.4));tube([(-.15,-1.2,.8),(-.15,-1.2,1.5),(-.15,-1.45,1.62)],.06,W());tor((.85,-1.2,-.25),.36,.06,W(),(0,math.pi/2,0));cube((.95,-1.2,-.25),(.06,.7,.13),W(),b=.02);cube((.95,-1.2,-.25),(.06,.13,.7),W(),b=.02);gl=mat('pw','#c8fbff',.1,emit=2.2,emitcol='#8af0ff')
 for x in(-1.1,-.45,.2):cyl((x,-1.86,-.2),.22,.1,gl,(math.pi/2,0,0));tor((x,-1.9,-.2),.23,.05,W(),(math.pi/2,0,0))
 sph((1.55,-1.35,-1.95),.5,mat('ang','#1a1a5a',.15,coat=1),(1.25,.8,.95));face((1.4,-1.82,-1.85),.55,'',gap=.4,er=.24);tube([(1.55,-1.4,-1.5),(1.5,-1.7,-1.0),(1.05,-1.8,-1.0)],.035,n);sph((1.0,-1.8,-1.08),.14,mat('lu','#fff8a0',.2,emit=8,emitcol='#ffec60'))
 for i in range(6):fishlet((-1.9+i*.32,-1.75,-1.35+.18*(i%3)),.4,'#38e0ff',-1)
 for i in range(16):bubble((.95+.22*math.sin(i*2),-1.5,.0+i*.13),.04+.03*(i%3))
 f=P('#2a6ad0',.1);tube([(1.7,.2,1.0),(1.75,.1,1.6),(1.7,0,2.15)],.28,f,radii=[1.5,1,.6]);
 for s in(-1,1):shape([(0,0),(s*.5,.55),(s*1.25,.62),(s*.85,.05)],.12,f,(1.7,0,2.1),b=.06,bez=True)
 sph((-1.7,.4,1.3),.42,W(),(1,1,.5));cyl((-1.7,.4,1.8),.24,.8,P('#ff4a3c'),r2=.12);sph((-1.7,.4,2.25),.12,mat('lp','#fff08a',emit=6))
def blob():
 world('#c07af0','#fff0fc','#ffffff',.8,low='#ff9ad8');sun((.62,.05,-.7),3.2,'#ffffff',.04);area((-6,-8,8),(0,0,1),4,420);jl=mat('jp','#ff6ac0',.06,trans=.45,ior=1.15,coat=1,sss=.3);disc(3.05,.6,jl,b=.28)
 for i in range(11):a=i/11*6.28;lathe([(0,-1.1-.5*(i%3)),(.18,-.9-.5*(i%3)),(.24,-.5),(.3,0)],jl,p=(math.cos(a)*2.5,math.sin(a)*2.4,-.35))
 sph((0,0,-.9),1.7,jl,(1,1,.7));hs=['#f0304a','#1e9cf0','#6cc81a','#ffc018','#a06bff']
 def bl(p,r,c,k=''):sph(p,r,mat('bl'+c,c,.07,coat=1,sss=.35),(1,1,.93));face((p[0],p[1]-r*.93,p[2]+r*.12),r*1.5,k,gap=.24,er=.13,mw=.24)
 t=mat('tubeg','#ffffff',.0,trans=1,ior=1.04,coat=1);lathe([(1.12,.35),(1.12,3.3)],t,p=(.2,.8,0),sub=False);lathe([(1.45,0),(1.5,.2),(1.25,.42),(1.15,.5)],W(),p=(.2,.8,0));lathe([(1.15,0),(1.3,.12),(1.1,.5),(.4,.72),(0,.75)],W(),p=(.2,.8,3.25));tor((.2,.8,3.3),1.22,.09,P('#ff4aa8'));random.seed(3)
 for i in range(15):a=i*2.4;bl((.2+math.cos(a)*.58,.8+math.sin(a)*.42,.75+.17*i),.36,hs[i%5])
 bl((-1.75,-1.1,.72),.8,hs[1],'yay');bl((1.75,-1.35,.6),.66,hs[0]);bl((-.2,-2.1,.45),.5,hs[3]);bl((.85,-2.2,.33),.36,hs[2]);bl((-2.35,.6,.45),.5,hs[2]);bl((2.4,.35,.42),.46,hs[4])
def bluff():
 world('#3a0a4a','#c84a9a','#ffd0e8',.6,low='#1a0428');sun((.62,.05,-.7),2.2,'#ffe0f0',.05);area((-5,-9,7),(0,0,1),3,650,'#fff0f8');area((6,2,6),(0,0,1),4,500,'#ff8ad0');v=mat('vel','#7a0f3a',.6,sss=.1);go=GO();dk=mat('stg','#2a0a34',.15,coat=1)
 disc(3.05,.45,dk,b=.12);tor((0,0,-.05),3.06,.09,go);lathe([(0,-2.3),(.5,-2.1),(1.5,-1.3),(2.7,-.45)],dk);bu=mat('bulb','#fff0b0',emit=6,emitcol='#ffd050')
 for i in range(30):a=i/30*6.283;sph((math.cos(a)*3.06,math.sin(a)*3.06,-.25),.085,bu,seg=12)
 for s in(-1,1):
  for i in range(6):lathe([(.3,0),(.24,1.6),(.26,3.6)],v,p=(s*(1.05+i*.32),1.75-.0*i,.0))
 for i in range(11):lathe([(.05,-.5+.12*abs(i-5)*.2),(.26,-.1),(.27,.35)],v,p=(-2.6+i*.52,1.55,3.6))
 tube([(-2.9,1.5,4.0),(0,1.4,4.35),(2.9,1.5,4.0)],.09,go);su=[('#e8203c','h'),('#1e9cf0','d'),('#3f9a14','l'),('#f09a00','s')]
 for i in range(5):
  a=(i-2)*-.27;x=(i-2)*.62;z=1.75-.12*abs(i-2)**1.5;cube((x,-.2-.05*i,z),(1.15,.05,1.7),W(),(0,-a,0),b=.1);c=['#e8203c','#1e9cf0','#ffb000','#3fa01a','#e8203c'][i];q=(x,-.27-.05*i,z)
  shape({0:[(0,-.34),(.34,.06),(.18,.3),(0,.14),(-.18,.3),(-.34,.06)],1:[(0,.42),(.26,-.05),(.14,-.3),(-.14,-.3),(-.26,-.05)],2:star(.4,.5,8),3:[(-.32,-.32),(-.26,.18),(.34,.34),(.2,-.24)],4:[(0,-.34),(.34,.06),(.18,.3),(0,.14),(-.18,.3),(-.34,.06)]}[i],.03,P(c),q,(math.pi/2,-a,0),b=.02)
 for i,(x,y,n,c) in enumerate(((-1.9,-1.4,7,'#e8203c'),(-1.25,-1.85,4,'#1e9cf0'),(1.75,-1.5,9,'#ffb000'),(2.3,-.95,5,'#2a9a5a'),(1.15,-1.95,3,'#a06bff'))):
  for j in range(n):cyl((x+.03*math.sin(j*2),y,.07+j*.12),.34,.1,P(c) if j%2==0 else W(),b=.03)
def chess():
 world('#a8c8c0','#ffffff','#ffffff',.85,low='#c8d8b0');sun((.7,.05,-.8),3.4,'#fff4dc',.05);area((-6,-8,8),(0,0,1),4,300);wd=noisecol(mat('wd','#e0b880',.5,coat=.3),'#c89858','#f0d4a0',1.2,8);wd.node_tree.nodes['Noise Texture'].inputs['Distortion'].default_value=3
 cube((0,0,-.25),(5.6,4.4,.35),wd,b=.06);cube((0,0,-.7),(4.6,3.5,.6),mat('stn','#d8dcd8',.6),b=.1);rockbase(2.0,1.6,noisecol(mat('gr2','#9aa4a0',.8),'#7a8482','#c0c8c0',2.6,8,bump=.3),6).location=(0,0,-.8)
 cube((-.75,-.15,-.03),(3.5,3.6,.14),mat('raked','#f4f0e6',.9),b=.03)
 for i in range(6):tor((-1.0,.1,.03),.95+.17*i,.028,mat('raked2','#e0d8c4',.9))
 m=gm('#3f8a14','#a4d844',3);
 for x,y,r in((2.15,.9,.85),(1.95,-1.0,.6),(-2.3,1.55,.5)):sph((x,y,-.05),r,m,(1,1,.55))
 grass([(2.15+a*.75,.9+b*.75,.35*math.sqrt(max(0,1-a*a-b*b))) for a,b,_ in onring(1,1600,3)],m,.12,.012)
 st=noisecol(mat('st2','#9aa4a0',.8),'#7a8482','#c0c8c0',2.6,8,bump=.3)
 for x,y,r in((2.5,-.2,.42),(1.7,1.5,.36),(-2.45,-1.3,.3)):sph((x,y,.12),r,st,(1.2,1,.8))
 wh=mat('ivory','#fbf8f0',.14,coat=1,sss=.2);bk=mat('jade','#0a5a4a',.1,coat=1,sss=.1)
 king((-1.0,.1,.05),1.5,wh);face((-1.0,-.38,1.62),.62,'',gap=.36);knight((.55,-1.1,.05),1.25,bk);pawn((-2.0,-1.35,.05),.95,wh);pawn((-.15,1.3,.05),.95,bk)
 tube([(2.2,1.0,.3),(2.0,1.05,1.3),(2.45,.95,2.1),(2.1,1.0,2.9)],.15,mat('bark','#8a5a34',.8),radii=[1.6,1.2,.9,.4]);random.seed(2);mr=noisecol(mat('maple','#f0502a',.5,sss=.3),'#e8301a','#ff9a3a',3,3)
 for c in((1.5,.9,2.5),(2.75,.9,2.55),(2.1,1.0,3.3)):
  for i in range(46):sph((c[0]+random.gauss(0,.36),c[1]+random.gauss(0,.28),c[2]+random.gauss(0,.2)),random.uniform(.1,.2),mr,seg=8)
 for i in range(16):sph((random.uniform(-2.3,2.5),random.uniform(-1.9,1.8),.07),.06,mr,(1,1,.2),seg=8)
 for s in(-1,1):cyl((-1.0+s*1.05,1.75,1.0),.1,2.0,P('#e8402a',.3));
 tube([(-2.5,1.75,2.12),(-1,1.75,2.0),(.5,1.75,2.12)],.12,P('#e8402a',.3));cube((-1.0,1.75,1.65),(2.4,.1,.14),P('#e8402a',.3),b=.02)
def king(p,s,m):
 lathe([(0,0),(.52*s,0),(.55*s,.1*s),(.42*s,.22*s),(.28*s,.4*s),(.2*s,.8*s),(.26*s,1.0*s),(.34*s,1.05*s),(.24*s,1.1*s),(.36*s,1.45*s),(.3*s,1.55*s),(0,1.6*s)],m,p=p);cube((p[0],p[1],p[2]+1.78*s),(.1*s,.08*s,.34*s),GO(),b=.02);cube((p[0],p[1],p[2]+1.8*s),(.28*s,.08*s,.1*s),GO(),b=.02)
def pawn(p,s,m):lathe([(0,0),(.42*s,0),(.44*s,.1*s),(.3*s,.2*s),(.17*s,.42*s),(.15*s,.6*s),(.26*s,.66*s),(.12*s,.72*s)],m,p=p);sph((p[0],p[1],p[2]+.92*s),.28*s,m)
def knight(p,s,m):
 lathe([(0,0),(.5*s,0),(.53*s,.1*s),(.4*s,.2*s),(.32*s,.34*s),(.0,.36*s)],m,p=p);shape([(x*s,y*s) for x,y in((-.3,.3),(.36,.3),(.4,.75),(.3,1.2),(.08,1.5),(.02,1.68),(-.1,1.5),(-.3,1.36),(-.56,1.08),(-.52,.9),(-.36,.88),(-.14,.98),(-.12,.86),(-.3,.6))],.3*s,m,p,b=.09*s);sph((p[0]-.14*s,p[1]-.25*s,p[2]+1.24*s),.075*s,W());sph((p[0]-.15*s,p[1]-.3*s,p[2]+1.24*s),.04*s,K())
 for i in range(6):sph((p[0]+(.42-.04*i*i*.3)*s,p[1],p[2]+(.62+.17*i)*s),.1*s,GO(),(1,1.6,1),seg=14)
IS=dict(reel=reel,spell=spell,park=park,plink=plink,deep=deep,blob=blob,bluff=bluff,chess=chess)
if __name__=='__main__':
 a=sys.argv[1:];sc=float(a.pop(0)) if a and a[0][0].isdigit() else 1;os.makedirs('raw/i',exist_ok=True);os.makedirs('out/i',exist_ok=True)
 for k in(a or list(IS)):
  try:reset();icam();bpy.context.scene.cycles.film_transparent_glass=False;IS[k]();render('i/'+k,int(600*sc),int(600*sc),int(24+36*sc),q=88)
  except Exception as e:
   import traceback;print('FAIL',k,e);traceback.print_exc()

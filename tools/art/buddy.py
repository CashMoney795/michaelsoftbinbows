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
def body(m):
 h=sph((0,0,HZ),HR,m,(1,.96,.95),seg=72)
 o=[lathe([(0,0),(1.15,0),(1.5,.08),(1.62,.42),(1.52,1.05),(1.25,1.8),(.92,2.4),(.55,2.72),(0,2.8)])]
 for s in(-1,1):
  o.append(tube([(s*.55,0,2.3),(s*1.1,-.06,2.28),(s*1.6,-.16,1.85),(s*1.85,-.26,1.25),(s*1.88,-.28,1.12)],.33))
  o.append(sph((s*1.87,-.28,1.1),.37))
 return[h,meld(o,m)]
def camera():cam((0,-20,Z(40)),(0,0,Z(40)),ortho=7)
def gel(name,a,b,c,d,**k):
 m=mat(name,b,k.pop('rough',.1),coat=1,sss=k.pop('sss',.35),**k);return ramp(m,[(0,a),(.32,b),(.62,c),(1,d)],lo=0,hi=5.2)

import bpy,math,random,sys,os,time
from mathutils import Vector
C=bpy.context
def hexc(h,a=1):
 h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in v)+(a,)
def reset():
 bpy.ops.wm.read_factory_settings(use_empty=True);global S;S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=48;c.use_denoising=True
 try:c.denoiser='OPENIMAGEDENOISE'
 except Exception as e:print('denoise',e)
 c.max_bounces=10;c.transparent_max_bounces=12;c.transmission_bounces=8;c.glossy_bounces=4;c.diffuse_bounces=3;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=6
 S.view_settings.view_transform='Standard';S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.threads_mode='AUTO';_m.clear();return S
CALM=[]
_m={}
def mat(name,col='#ffffff',rough=.25,metal=0,trans=0,ior=1.45,coat=0,emit=0,emitcol=None,sss=0,alpha=1,ssscol=None,spec=.5,irid=0):
 k=(name,col,rough,metal,trans,coat,emit,sss,alpha)
 if k in _m:return _m[k]
 m=bpy.data.materials.new(name)
 try:m.use_nodes=True
 except:pass
 b=m.node_tree.nodes.get('Principled BSDF');i=b.inputs
 i['Base Color'].default_value=hexc(col);i['Roughness'].default_value=rough;i['Metallic'].default_value=metal;i['IOR'].default_value=ior
 i['Transmission Weight'].default_value=trans;i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.04;i['Alpha'].default_value=alpha
 if sss:i['Subsurface Weight'].default_value=sss;i['Subsurface Radius'].default_value=(.5,.5,.5);i['Subsurface Scale'].default_value=.6
 if emit:i['Emission Color'].default_value=hexc(emitcol or col);i['Emission Strength'].default_value=emit
 if irid and 'Thin Film Thickness' in i:i['Thin Film Thickness'].default_value=irid;i['Thin Film IOR'].default_value=1.6
 if trans>.5:m['glass']=1
 _m[k]=m;return m
def ramp(m,stops,axis='Z',lo=0,hi=1,target='Base Color',obj=True):
 """vertical (object/generated) gradient into an input"""
 n=m.node_tree.nodes;l=m.node_tree.links;t=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');mp=n.new('ShaderNodeMapRange');r=n.new('ShaderNodeValToRGB')
 mp.inputs['From Min'].default_value=lo;mp.inputs['From Max'].default_value=hi;l.new(t.outputs['Position'],s.inputs[0]);l.new(s.outputs[axis],mp.inputs['Value']);l.new(mp.outputs[0],r.inputs[0])
 e=r.color_ramp.elements
 while len(e)<len(stops):e.new(.5)
 for x,(p,c) in zip(e,stops):x.position=p;x.color=hexc(c)
 l.new(r.outputs[0],n['Principled BSDF'].inputs[target]);return m
def noisecol(m,c1,c2,scale=5,detail=4,lo=.35,hi=.65,bump=0,distort=0):
 n=m.node_tree.nodes;l=m.node_tree.links;t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=detail;t.inputs['Distortion'].default_value=distort;g=n.new('ShaderNodeNewGeometry');l.new(g.outputs['Position'],t.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=lo;r.color_ramp.elements[1].position=hi;r.color_ramp.elements[0].color=hexc(c1);r.color_ramp.elements[1].color=hexc(c2);l.new(t.outputs[0],r.inputs[0]);l.new(r.outputs[0],n['Principled BSDF'].inputs['Base Color'])
 if bump:b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;l.new(t.outputs[0],b.inputs['Height']);l.new(b.outputs[0],n['Principled BSDF'].inputs['Normal'])
 return m
def fin(o,m=None,smooth=True):
 if m and m.get('glass'):o.visible_shadow=False
 if m:
  o.data.materials.clear();o.data.materials.append(m)
 if smooth and hasattr(o.data,'polygons'):
  for p in o.data.polygons:p.use_smooth=True
 return o
def sph(p,r=1,m=None,sc=(1,1,1),rot=(0,0,0),seg=48):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=p,rotation=rot);o=bpy.context.object;o.scale=sc;return fin(o,m)
def bev(o,w=.05,s=4):
 b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=s;b.limit_method='ANGLE';b.angle_limit=.6;return o
def cube(p,s,m=None,rot=(0,0,0),b=.05,seg=4):
 bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=rot);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if b:bev(o,b,seg)
 fin(o,m);return o
def cyl(p,r,h,m=None,rot=(0,0,0),r2=None,b=.03,v=64):
 if r2 is None:bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h,location=p,rotation=rot)
 else:bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r2,depth=h,location=p,rotation=rot)
 o=bpy.context.object
 if b:bev(o,b)
 return fin(o,m)
def tor(p,R,r,m=None,rot=(0,0,0),sc=(1,1,1)):
 bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=p,rotation=rot,major_segments=72,minor_segments=20);o=bpy.context.object;o.scale=sc;return fin(o,m)
def tube(pts,r=.05,m=None,cyc=False,radii=None,res=12):
 cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;cu.resolution_u=res;cu.use_fill_caps=True;s=cu.splines.new('NURBS');s.points.add(len(pts)-1)
 for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=radii[i] if radii else 1
 s.order_u=min(4,len(pts));s.use_endpoint_u=not cyc;s.use_cyclic_u=cyc;o=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(o)
 if m:cu.materials.append(m)
 return o
def lathe(prof,m=None,p=(0,0,0),steps=72,sub=True):
 """prof: [(radius,z)] bottom to top"""
 v=[(r,0,z) for r,z in prof];me=bpy.data.meshes.new('l');me.from_pydata(v,[(i,i+1) for i in range(len(v)-1)],[]);o=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(o);o.location=p
 if sub:s0=o.modifiers.new('s0','SUBSURF');s0.levels=2;s0.render_levels=2
 s=o.modifiers.new('s','SCREW');s.steps=steps;s.render_steps=steps;s.use_smooth_shade=True;s.use_merge_vertices=True;s.merge_threshold=.001;s.use_normal_calculate=True
 if m:
  me.materials.append(m)
  if m.get('glass'):o.visible_shadow=False
 return o
def shape(pts,depth=.1,m=None,p=(0,0,0),rot=(math.pi/2,0,0),b=.04,closed=True,bez=False,holes=()):
 """flat outline (x,y) extruded; default faces the camera"""
 cu=bpy.data.curves.new('s','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=depth/2;cu.bevel_depth=b;cu.bevel_resolution=4;cu.resolution_u=10
 for P in(pts,*holes):
  s=cu.splines.new('NURBS' if bez else 'POLY');s.points.add(len(P)-1)
  for i,q in enumerate(P):s.points[i].co=(q[0],q[1],0,1)
  s.use_cyclic_u=True
  if bez:s.order_u=4
 o=bpy.data.objects.new('s',cu);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=rot
 if m:cu.materials.append(m)
 return o
def text(t,size=1,m=None,p=(0,0,0),rot=(math.pi/2,0,0),depth=.08,b=.015,font=None):
 cu=bpy.data.curves.new('x','FONT');cu.body=t;cu.size=size;cu.extrude=depth;cu.bevel_depth=b;cu.align_x='CENTER';cu.align_y='CENTER'
 if font:cu.font=bpy.data.fonts.load(font)
 o=bpy.data.objects.new('x',cu);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=rot
 if m:cu.materials.append(m)
 return o
def mb(balls,m=None,res=.08,th=.6):
 """melt spheres together: [(x,y,z,r)]"""
 me=bpy.data.metaballs.new('m');me.resolution=res;me.render_resolution=res;me.threshold=th
 for q in balls:
  e=me.elements.new();e.co=q[:3];e.radius=q[3]
  if len(q)>4:e.type='ELLIPSOID';e.size_x,e.size_y,e.size_z=q[4]
 o=bpy.data.objects.new('m'+str(random.random()),me);bpy.context.collection.objects.link(o)
 if m:me.materials.append(m)
 return o
def area(p,to,size,power,col='#ffffff',sy=None,cam=False):
 l=bpy.data.lights.new('a','AREA');l.energy=power;l.color=hexc(col)[:3];l.size=size
 if sy:l.shape='RECTANGLE';l.size_y=sy
 o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=cam;return o
def sun(rot=(.7,.2,.6),e=3,col='#fff4dc',ang=.02):
 l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=hexc(col)[:3];l.angle=ang;o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=rot;return o
def world(top='#3f9ee8',mid='#bfe8ff',bot='#e8f8ff',e=1,horizon=.5,low=None):
 w=bpy.data.worlds.new('w');bpy.context.scene.world=w
 try:w.use_nodes=True
 except:pass
 n=w.node_tree.nodes;l=w.node_tree.links;bg=n.get('Background') or n.new('ShaderNodeBackground');tc=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;r=n.new('ShaderNodeValToRGB');l.new(tc.outputs['Generated'],s.inputs[0]);l.new(s.outputs['Z'],mr.inputs['Value']);l.new(mr.outputs[0],r.inputs[0]);el=r.color_ramp.elements;el[0].position=0;el[0].color=hexc(low or bot);a=el.new(horizon);a.color=hexc(bot);b=el.new(horizon+.09);b.color=hexc(mid);el[-1].position=horizon+.33;el[-1].color=hexc(top);l.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=e;return w
def cam(p,to,lens=50,ortho=None,clip=500):
 c=bpy.data.cameras.new('c');c.lens=lens;c.clip_end=clip
 if ortho:c.type='ORTHO';c.ortho_scale=ortho
 o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o;return o
def render(name,w,h,spp=48,clear=True,q=88,keep=False):
 from PIL import Image
 s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.cycles.samples=spp;s.render.film_transparent=clear;f=f'/tmp/art/raw/{name}.png';s.render.filepath=f;t=time.time();bpy.ops.render.render(write_still=True)
 im=Image.open(f)
 if clear and CALM:im=CALM[0](im.convert('RGBA'))
 if not clear:im=im.convert('RGB')
 os.makedirs('/tmp/art/out',exist_ok=True);o=f'/tmp/art/out/{name}.webp';im.save(o,'WEBP',quality=q,method=6,alpha_quality=90);print(name,f'{time.time()-t:.1f}s',os.path.getsize(o)//1024,'KB',flush=True)
def studio(k=1):
 """soft daylight box with window-shaped reflections, the Aero product shot look"""
 world('#dff3ff','#ffffff','#cfe6f2',.55,low='#7fb0c8')
 area((-3.2,-5,6.5),(0,0,2),3.2,330*k,'#ffffff',2.2);area((5,-3,3),(0,0,2),2,150*k,'#dff2ff',4);area((0,5,5),(0,0,2),4,260*k,'#ffffff',1.2);area((0,-4,-2),(0,0,2),4,50*k,'#bfe9ff',2)
def delete(*o):
 for x in o:bpy.data.objects.remove(x,do_unlink=True)

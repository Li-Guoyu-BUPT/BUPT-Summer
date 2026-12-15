import sys,os
sys.path.append(os.path.abspath('work/lib'))
import bpy as b,random,math
from math import *
from mathutils import Vector
from shapely.geometry import Polygon,LineString,Point,box
from shapely.geometry.polygon import orient
random.seed(19)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
mats={}
V=[];F=[];M=[]
def face(p,c):
 F.append(list(range(len(V),len(V)+len(p))));V.extend(p);M.append(c)
def flush(name,group):
 if not F:return
 mesh=b.data.meshes.new(name);mesh.from_pydata(V,[],F)
 cols=list(dict.fromkeys(M))
 for c in cols:
  if c not in mats:
   mat=b.data.materials.new(c);mat.diffuse_color=[(i/255)**2.2 for i in bytes.fromhex(c)]+[1];mat.use_nodes=True;mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=mat.diffuse_color;mats[c]=mat
  mesh.materials.append(mats[c])
 mesh.polygons.foreach_set('material_index',[cols.index(c) for c in M])
 mesh.validate();mesh.update()
 o=b.data.objects.new(name,mesh)
 if group not in b.data.collections:s.collection.children.link(b.data.collections.new(group))
 b.data.collections[group].objects.link(o)
 V.clear();F.clear();M.clear()
def slab(g,z,c,h=0):
 if g.is_empty:return
 if g.geom_type!='Polygon':
  for a in getattr(g,'geoms',[]):slab(a,z,c,h)
  return
 g=g.simplify(.025)
 if g.is_empty:return
 if h and g.interiors:
  g=orient(g)
  slab(g,z+h,c)
  for ring in [g.exterior,*g.interiors]:
   p=list(ring.coords)
   for a,d in zip(p,p[1:]):face([(*a,z),(*d,z),(*d,z+h),(*a,z+h)],c)
  return
 if not h and (g.interiors or len(g.exterior.coords)>35):
  from shapely.ops import triangulate
  for tri in triangulate(g):
   if g.covers(tri.representative_point()):face([(x,y,z) for x,y in list(orient(tri).exterior.coords)[:-1]],c)
  return
 p=list(orient(g).exterior.coords)[:-1]
 face([(x,y,z+h) for x,y in p],c)
 if h:
  face([(x,y,z) for x,y in p[::-1]],c)
  for a,d in zip(p,p[1:]+p[:1]):face([(*a,z),(*d,z),(*d,z+h),(*a,z+h)],c)
def line(p,w,z,c):slab(LineString(p).buffer(w/2,quad_segs=3),z,c)
def source(file):exec(open('work/'+file+'.py',encoding='utf8').read(),globals())
source('detail3')
source('forest')
def sports(x,y):
 axis=LineString([(x,y-41),(x,y+41)])
 slab(axis.buffer(50,quad_segs=36),.201,'279b88')
 slab(axis.buffer(47.4,quad_segs=36),.21,'cb603d')
 for i in range(9):
  a,d=[list(axis.buffer(47.2-i*1.23-r,quad_segs=36).exterior.coords) for r in [0,.14]]
  for j in range(len(a)-1):face([(*a[j],.3),(*d[j],.3),(*d[j+1],.3),(*a[j+1],.3)],'fff8e9')
 slab(axis.buffer(37.4,quad_segs=36),.32,'7b9d5b')
 for i in range(12):slab(box(x-34,y-53+i*9,x+34,y-44+i*9),.37,['639c57','72ad62'][i%2])
 for g in [box(x-33,y-52,x+33,y+52),Point(x,y).buffer(9),*[box(x-20,y+j*52,x+20,y+j*36) for j in (-1,1)]]:
  p=list(g.exterior.coords)
  for a,d in zip(p,p[1:]):line([a,d],.32,.4,'ffffff')
 line([(x-33,y),(x+33,y)],.34,.4,'ffffff')
 flush('田径场','02 · 体育')
exec(open('work/data.py',encoding='utf8').read())
source('layout4')
slab(camp.buffer(26),-9,'8b8777',9)
slab(camp,0,'779453',.08)
flush('西土城校区','03 · 场地')
obs=[];roads=[];paths=[]
for t,p in ways:
 if 'highway' in t:
  w={'footway':2.6,'path':2,'steps':2,'service':5,'residential':7,'pedestrian':5}.get(t['highway'],6)
  g=LineString(p).buffer(w/2).intersection(camp)
  if not g.is_empty:
   (paths if w<4 else roads).append(g);obs.append(g)
for gs,z,c in [(paths,.107,'dcd0b9'),(roads,.126,'828483')]:
 union=unary_union(gs)
 slab(union.buffer(.48),z-.008,'c6bea9')
 slab(union,z,c)
flush('道路与步道','03 · 场地')
sports(189,-252)
obs.extend([box(133,-349,244,-157),box(65,-54,196,13)])
for t,p in ways:
 if t.get('leisure')=='pitch' and len(p)>3 and t.get('sport') in ['tennis','tennis;volleyball','basketball']:
  g=Polygon(p).buffer(0)
  if camp.contains(g) and g.area>100:
   obs.append(g);slab(g,.21,'426890');slab(g.buffer(-1),.22,'ffffff');slab(g.buffer(-1.24),.23,'507ca4')
   x,y=g.centroid.coords[0];a,d,e,f=g.bounds
   line([(a+1,y),(e-1,y)] if f-d>e-a else [(x,d+1),(x,f-1)],.25,.24,'ffffff')
flush('球场','02 · 体育')
slab(box(239,-57,260,-40),.135,'b7b4ae')
obs.append(box(238,-60,262,-39))
flush('东门铺装','03 · 场地')
source('sport3')
source('street2')
source('features4')
source('block4')
source('avenue3')
source('east')
source('landmarks4')
exec(open('work/civic3.py',encoding='utf8').read())
stands()
for i,(t,g) in enumerate(B):
 name=t.get('name','附属建筑')
 n=int(t.get('building:levels',1 if g.area<160 else 2 if g.area<400 or any(k in name for k in ['食堂','餐厅','会堂']) else 6 if '公寓' in name else 5))
 obs.append(g);slab(g.buffer(1.25),.14,'cac4b6')
 if i in (77,97,98):continue
 if i==38:sports_hall(g);continue
 if i==49:hotel(g);continue
 if i in [5,6,7,8]:dorm(g,15 if i in [5,6] else (12 if i==8 else 10),name,i);continue
 if i==2:retail_block();continue
 if i in [74,88,89,90]:continue
 if i==62:hall4(g);continue
 if i==12:southern(g);continue
 if civic(g,name):continue
 n={89:1,9:6,10:6,43:5,44:5,64:3,0:4,34:4,35:4,38:3,42:3,50:3,53:9,39:6,46:2,49:12,2:1,82:2,83:1,4:5,41:6,32:6}.get(i,n)
 if 'landmark' in globals() and landmark(t,g,name):continue
 for q in getattr(g,'geoms',[g]):building(q.simplify(.37),n,name)
obs.extend([box(7,-203,22,-147),box(93,-118,128,-86),box(-196,13,-174,64)])
plaza4()
road4()
ground_stairs()
free=camp.buffer(-2).difference(unary_union(obs).buffer(3))
from shapely.prepared import prep
free=prep(free);trees=[]
for i in range(5500):
 x=random.uniform(-250,270);y=random.uniform(-524,244)
 if free.contains(Point(x,y)) and all((a-x)**2+(d-y)**2>29 for a,d in trees):
  tree(x,y);trees.append((x,y))
flush('林荫 · '+str(len(trees)),'04 · 植被')
json.dump(trees+avenue_trees+extraTrees,open('work/trees4.json','w'))
source('context2')
source('export4')
if os.environ.get('ONLY_GLTF'):sys.exit()
def aim(o,pos):
 o.location=pos;o.rotation_euler=(Vector((10,-140,5))-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add();cam=s.camera=b.context.object;aim(cam,(890,-600,1030));cam.data.type='ORTHO';cam.data.ortho_scale=1100;cam.data.clip_end=4000
b.ops.object.light_add(type='SUN');sun=b.context.object;aim(sun,(-550,-450,630));sun.data.energy=3.6;sun.data.color=(1,.846,.65);sun.data.angle=.08
s.world=b.data.worlds.new('Sky');s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.39,.54,.75,1)
s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.max_bounces=2;s.cycles.use_denoising=True
s.render.resolution_x=3840;s.render.resolution_y=2400;s.render.resolution_percentage=int(os.environ.get('SCALE',100))
s.render.filepath='//Campus.png'
s.render.use_file_extension=True
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.2
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  r=a.spaces.active;r.region_3d.view_perspective='CAMERA';r.overlay.show_overlays=False;r.shading.color_type='MATERIAL'
b.data.texts.new('来源与精度').write('© OpenStreetMap contributors | ODbL https://www.openstreetmap.org/copyright | Geofabrik Beijing. Esri World Imagery 目视核对。楼高、立面、树木与场地细节为示意。北为 +Y，单位米。')
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('outputs/v4/BUPT.blend'))
s.render.filepath=os.path.abspath('outputs/v4/Campus.png')
b.ops.render.render(write_still=True)

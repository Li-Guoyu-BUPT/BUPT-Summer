import struct, numpy as np
def glb():
 doc=dict(asset=dict(version="2.0",generator="BUPT Summer",copyright="Map data © OpenStreetMap contributors ODbL"),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],materials=[dict(doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.79))],bufferViews=[],accessors=[])
 buf=bytearray()
 def acc(arr,ty,ct,**kw):
  idx=len(doc['accessors'])
  data=arr.tobytes()
  doc['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=len(data)))
  buf.extend(data);buf.extend(bytes(-len(buf)%4))
  doc['accessors'].append(dict(bufferView=idx,componentType=ct,count=len(arr),type=ty,**kw))
  return idx
 for o in s.objects:
  if o.type!='MESH':continue
  m=o.data;m.calc_loop_triangles()
  def read(seq,key,width,typ):
   data=np.empty(len(seq)*width,dtype=typ);seq.foreach_get(key,data);return data.reshape(-1,width)
  pos=read(m.vertices,'co',3,'f')[:,[0,2,1]];pos[:,2]*=-1
  tri=read(m.loop_triangles,'vertices',3,'i')
  normals=read(m.polygons,'normal',3,'f')[:,[0,2,1]];normals[:,2]*=-1
  counts=read(m.polygons,'loop_total',1,'i').ravel()
  n=np.repeat(normals,counts,axis=0)
  colors=np.array([list(mat.diffuse_color) for mat in m.materials])
  c=np.repeat(colors[read(m.polygons,'material_index',1,'i').ravel()],counts,axis=0)
  assert len(pos)==len(c)
  attrs=dict(POSITION=acc(pos,'VEC3',5126,min=pos.min(0).tolist(),max=pos.max(0).tolist()),NORMAL=acc(n,'VEC3',5126),COLOR_0=acc(np.clip(c*255+.5,0,255).astype('uint8'),'VEC4',5121,normalized=True))
  prim=dict(attributes=attrs,indices=acc(tri.flatten().astype('uint32'),'SCALAR',5125),material=0)
  i=len(doc['meshes']);doc['meshes'].append(dict(primitives=[prim],name=o.name));doc['nodes'].append(dict(mesh=i,name=o.name));doc['scenes'][0]['nodes'].append(i)
 doc['buffers']=[dict(byteLength=len(buf))]
 meta=json.dumps(doc,separators=(',',':')).encode();meta+=b' '*(-len(meta)%4)
 with open('outputs/v4/campus.glb','wb') as out:
  out.write(struct.pack('<4sIIII',b'glTF',2,28+len(meta)+len(buf),len(meta),0x4e4f534a));out.write(meta);out.write(struct.pack('<II',len(buf),0x004e4942));out.write(buf)
glb()

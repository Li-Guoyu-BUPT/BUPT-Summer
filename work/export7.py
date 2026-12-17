"""Blender 4.5: blender -b BUPT-Day.blend -P work/export7.py
Export a shared, indexed campus. Detailed faces come last for distance culling."""
import bpy,sys
shahe="--shahe" in sys.argv
import gzip
import json
import struct
import numpy as np
from pathlib import Path

root=Path(__file__).resolve().parent
scene=bpy.context.scene
if shahe:scene.frame_set(2)
doc=dict(asset=dict(version="2.0",generator="BUPT Summer",copyright="Map data © OpenStreetMap contributors ODbL"),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],materials=[dict(doubleSided=True,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.79))],bufferViews=[],accessors=[])
data=bytearray()
def attr(a,t,c,**opts):
    i=len(doc["accessors"])
    view={}
    if c in (5120,5121):
        a=np.pad(a.reshape(len(a),-1),((0,0),(0,4-a.reshape(len(a),-1).shape[1])))
        view['byteStride']=4
    buf=a.tobytes()
    doc["bufferViews"].append(dict(buffer=0,byteOffset=len(data),byteLength=len(buf),**view))
    data.extend(buf);data.extend(bytes(-len(data)%4))
    doc["accessors"].append(dict(bufferView=i,componentType=c,count=len(a),type=t,**opts))
    return i
def read(seq,key,width,typ):
    x=np.empty((len(seq),width),dtype=typ)
    seq.foreach_get(key,x.ravel())
    return x
def surface(m):
    key=m.name
    if shahe:
        if key=='275955':return 8
        if key in 'a35d48 9e5443 964c39 934e3c'.split():return 9
        if key in 'd7dde0 b9aba0 cebcae 96938c 98968f'.split():return 4
    if key in '325067 547189 3e596a 6f8389 45647a 385b7e 7092a5 345b78 294955 38565b 42626a 4478a1 467494 34628a 44657d 405b70 4b6c86 668fae 285878 304454 43596a 456377 314952 647b85 516875 478890 668789 28383b 1d364b 213442 243e50 284457 304553 415b63 324855 334855 476272 68787b 64888d 36434a 344853'.split():return 1
    if key in '828483 888783 797b7a 777979'.split():return 2
    if key in '779453 778169 639c57 72ad62 7b9d5b'.split():return 3
    if key in 'c4bfb4 c6bea9 dcd0b9 c7bfb2 b2aca0 b38c80 b48e80 c5beb2 d4cfc1 cac4b6 b7b4ae dcd8d2 d6d1c9 e1dbd2 c6bfb5 b9b6ac b08779 c4bdb2 d3cec5 cfc8bb'.split():return 4
    if key in 'fff0bf ffeab8 f5efcf ffdc83 fff9ec'.split():return 5
    if key in '8f989c 606f79 545b63 8e989e 94aaaa 7b939d a8a499'.split():return 6
    if key.startswith('片麻岩'):return 7
    return 0
def emit(name,pos,n,col,tag,tri):
    v=pos[tri]
    area=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)
    tr=tri[np.argsort(-area,kind='stable')]
    ix=np.unique(tr)
    tr=np.searchsorted(ix,tr)
    p=pos[ix]
    attrs=dict(POSITION=attr(p,'VEC3',5126,min=p.min(0).tolist(),max=p.max(0).tolist()),
        NORMAL=attr(np.clip(np.rint(n[ix]*127),-127,127).astype('i1'),'VEC3',5120,normalized=True),
        COLOR_0=attr(np.clip(col[ix]*255+.5,0,255).astype('u1'),'VEC3',5121,normalized=True),
        _SURFACE=attr(tag[ix].astype('u1'),'SCALAR',5121))
    small=len(ix)<65535
    prim=dict(attributes=attrs,indices=attr(tr.ravel().astype('u2' if small else 'u4'),'SCALAR',5123 if small else 5125),material=0)
    i=len(doc['meshes'])
    extras=dict(lods=[int(3*(area>=a).sum()) for a in (.008,.105,1.5)])
    doc['meshes'].append(dict(primitives=[prim],name=name))
    doc['nodes'].append(dict(mesh=i,name=name,extras=extras))
    doc['scenes'][0]['nodes'].append(i)
plants=[]
for o in scene.objects:
    if o.type not in ('MESH','FONT') or o.name.startswith('蓝金灯光水柱'):continue
    if shahe:
        if o.name.startswith(('落雪','阵雨','沿街草丛','水花','路缘积雪')):continue
        kind=next((k for p,k in [('阔叶',0),('垂柳',0),('油松',1),('冬青',2)] if o.name.startswith(p)),None)
        if kind is not None:
            x,y,h=o.location
            if abs(x)<600 and abs(y)<480:plants.append([kind,*(round(v,3) for v in (x,h,-y,o.scale.x,o.scale.z,o.rotation_euler.z))])
            continue
        if o.users_collection[0].name[:2] in ('08','11'):continue
    if o.users_collection[0].name.startswith('08'):
        kind={'阔叶':0,'油松':1,'冬青':2,'草簇植被':3}[o.name.split(' ')[0]]
        x,y,h=o.location
        plants.append([kind,*(round(v,3) for v in (x,h,-y,o.scale.x,o.scale.z,o.rotation_euler.z))])
        continue
    m=o.data if o.type=='MESH' else o.to_mesh()
    m.calc_loop_triangles()
    if not len(m.loop_triangles):continue
    p=read(m.vertices,'co',3,'f')
    if shahe or o.type=='FONT':
        p=(p@np.array(o.matrix_world)[:3,:3].T+np.array(o.location)).astype('f')
    p=p[:,[0,2,1]];p[:,2]*=-1
    loop=read(m.loops,'vertex_index',1,'i').ravel()
    pos=p[loop]
    idx=read(m.loop_triangles,'loops',3,'i')
    count=read(m.polygons,'loop_total',1,'i').ravel()
    n=read(m.polygons,'normal',3,'f')
    if shahe:
        n=n@np.linalg.pinv(np.array(o.matrix_world)[:3,:3])
        n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-8)
    n=n[:,[0,2,1]];n[:,2]*=-1
    n=np.repeat(n,count,axis=0)
    ids=np.repeat(read(m.polygons,'material_index',1,'i').ravel(),count)
    col=np.array([list(mat.diffuse_color[:3]) if not mat.name.startswith('片麻岩') else [.38,.34,.28] for mat in m.materials])[ids]
    tag=np.array([surface(mat) for mat in m.materials])[ids]
    if o.name.startswith('西门 · 蓝牌'):
        ctr=pos[idx].mean(axis=1)
        u=(ctr[:,0]+232)*.039+(ctr[:,2]-191.05)*.99924
        for sign,token in [(1,'GateRight'),(-1,'GateLeft')]:
            emit(token,pos,n,col,tag,idx[(u*sign>0)&(abs(u)<3.9)])
        idx=idx[abs(u)>=3.9]
    if shahe and o.name.startswith('校外环境'):
        # The Blender batch also contains the campus lawn. Keep it in aerial view.
        lawn = ids[idx[:,0]] == m.materials.find('779453')
        if lawn.any():emit('CampusLawn',pos,n,col,tag,idx[lawn])
        emit('SurroundingsShahe',pos,n,col,tag,idx[~lawn])
    else:emit(o.name,pos,n,col,tag,idx)
assert len(plants)>(200 if shahe else 2000) and len(doc['nodes'])>(45 if shahe else 150)
doc['buffers']=[dict(byteLength=len(data))]
meta=json.dumps(doc,separators=(',',':')).encode()
meta+=b' '*(-len(meta)%4)
with open(root.parent/('docs/shahe8.bin' if shahe else 'docs/campus7.bin'),'wb') as stream:
    with gzip.GzipFile(filename='',fileobj=stream,mode='wb',compresslevel=7,mtime=0) as out:
        out.write(struct.pack('<4sIIII',b'glTF',2,28+len(meta)+len(data),len(meta),0x4e4f534a))
        out.write(meta);out.write(struct.pack('<II',len(data),0x004e4942));out.write(data)
(root/('shahe-plants.json' if shahe else 'plants7.json')).write_text(json.dumps(plants,separators=(',',':')))
print('campus',len(doc['nodes']),len(data),len(plants))

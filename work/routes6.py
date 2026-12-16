"""Intersect campus walkable centerlines with clear space, then node the network."""
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from pathlib import Path
import json, math
exec(Path('work/data.py').read_text(encoding='utf8'))
border,*walls=json.loads(Path('work/collision4.json').read_text())
trees=[(x,-z) for k,x,_,z,*_ in json.loads(Path('work/plants7.json').read_text()) if k<2]
avoid=[Polygon(p).buffer(1.31) for p in walls]+[Point(x,-y).buffer(1.42) for x,y in trees]
for d in [-10.15,-5.15,5.15,10.15]:
 for y in (0,3):
  avoid.append(Point(-232+.039*d+y,191.05+.999*d-.039*y).buffer(2.1))
clear=Polygon(border).buffer(-1.2).difference(unary_union(avoid))
lines=[LineString([(x,-y) for x,y in p]) for t,p in ways if t.get('highway') in ['path','footway','pedestrian','service'] and not t.get('bridge') and t.get('area')!='yes']
network=unary_union(lines).intersection(clear)
points=[];ids={};adj=[]
def node(p):
 key=tuple(round(c,3) for c in p)
 if key not in ids:
  ids[key]=len(points);points.append(key);adj.append(set())
 return ids[key]
for l in network.geoms:
 if l.geom_type!='LineString':continue
 seq=[node(p) for p in l.coords]
 for a,b in zip(seq,seq[1:]):
  if a!=b:adj[a].add(b);adj[b].add(a)
seen=set();edges=[]
for a in range(len(points)):
 if a in seen:continue
 todo=[a];part=set()
 while todo:
  b=todo.pop()
  if b in part:continue
  part.add(b);todo.extend(adj[b]-part)
 seen.update(part)
 links=[(points[i],points[j]) for i in sorted(part) for j in sorted(adj[i]) if i<j]
 if sum(math.dist(*e) for e in links)>60:edges.extend(links)
Path('work/routes6.json').write_text(json.dumps(edges,separators=(',',':')))
print(len(edges),round(sum(math.dist(*e) for e in edges)),[e for e in edges if LineString(e).distance(Point(-231,191))<12])

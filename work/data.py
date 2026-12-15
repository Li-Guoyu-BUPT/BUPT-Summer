import json
from shapely.ops import unary_union
def xy(x,y):return ((x-310)*.915,(585-y)*.915)
def geo(lon,lat):return ((lon-116.34246826171875)*85350-870*.915,(lat-39.96870074491694)*111320+875*.915)
ways=[(t,[geo(*p) for p in ps]) for t,ps in json.load(open('work/ways.json',encoding='utf8')) if len(ps)>1]
camp=next(Polygon(p) for t,p in ways if t.get('wikidata')=='Q4881210' and len(p)>5)
B=[(t,Polygon(p).buffer(0)) for t,p in ways if 'building' in t and len(p)>2 and camp.contains(Polygon(p).representative_point())]

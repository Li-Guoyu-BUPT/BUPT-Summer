from shapely.affinity import scale
def correct_map():
    # Recover multipolygons omitted by the way-only importer.
    raw={w['id']:w for w in json.load(open('work/map.json',encoding='utf8'))['elements']}
    def ring(i):return [geo(n['lon'],n['lat']) for n in raw[i]['geometry']]
    for name,out,holes in [('图书馆',399008790,[1375865632,1375865633]),('学生10号公寓',399014219,[1376633931]),('校医院',344373140,[])]:
        B.append(({'name':name},Polygon(ring(out),[ring(i) for i in holes])))
    for i,n in {3:'学生12号公寓',41:'学生7号公寓',49:'北邮科技大厦',1:'集成电路学院',38:'体育馆与游泳馆',70:'东配楼',39:'创新楼',75:'快递站'}.items():B[i][0]['name']=n
    def path(g):return [[round(x,2),round(-y,2)] for x,y in g.exterior.coords]
    for i,n in {32:'鸿通楼',36:'财务处',37:'资产管理处',50:'学生食堂',79:'中门邮局',81:'物业中心与配电室',88:'综合服务大厅',89:'学苑风味餐厅',90:'商业服务门面',42:'综合食堂',22:'国际学院楼',82:'基建修缮部'}.items():B[i][0]['name']=n
correct_map()
nodes=json.load(open('work/nodes3.json',encoding='utf8'))
doors=[Point(x,y) for tag,x,y in nodes if tag in ('main','yes','entrance')]
for k,x,y in [(3,-228,122),(4,-225,21),(34,0,-115),(46,-53,112)]:
    g=B[k][1]
    doors.append(g.exterior.interpolate(g.exterior.project(Point(x,y))))
south_parts=[(k,B[12][1].intersection(box(*r))) for k,r in [('A',(-79,-430,-59,-360)),('B',(-105,-424,-79,-403)),('C',(-105,-384,-79,-360)),('D',(-128,-424,-105,-360))]]
def path(g):return [[round(x,2),round(-y,2)] for x,y in g.exterior.coords]
blocks=[box(-59.2,-31.25,-56.8,-28.75),box(-142.25,-187.9,-137.75,-179.9),box(-46,-181,-42,-177)]
coll=[path(camp.union(box(-257,-204,-224,-178)))]+[path(g) for i,(t,g) in enumerate(B) if i not in [12,98]]+[path(g) for k,g in south_parts]+[path(g) for g in blocks]
json.dump(coll,open('work/collision4.json','w'))

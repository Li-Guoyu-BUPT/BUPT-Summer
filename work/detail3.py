def building(g,n,name):
 g=orient(g);h=n*3.5+.2
 dorm='公寓' in name
 gym='体育馆' in name or name=='球馆与游泳馆'
 c=random.choice(['ce936e','c98a69','ac6145','b56b53'] if dorm else ['e4caae','e4d6c2','c28868','d9b894','d39e7f'])
 if gym:c='e6e1d8'
 if '科技大厦' in name:c='955a4a'
 if '幼儿园' in name:
  c='efbf43'
  slab(g.buffer(.2),.21,'da7739',2.9)
  slab(g.buffer(.55),h+.42,'32669b',.3)
  for j in range(3):
   slab(box(112,-388.6,124,-385),.54+j*3.5,'fff9e8',.21)
   slab(box(112,-388.6,124,-388.36),.74+j*3.5,'ebe9e4',.83)
 if name in ['教一楼','教二楼','行政办公楼','财务处','后勤处']:c='e7e2d4'
 if dorm:c='d8bdaa' if n<7 else 'e7e1d6'
 if '食堂' in name:c='e2d9c9'
 if name in ['综合服务楼','物美','商业服务门面','学生食堂','学苑风味餐厅','集成电路学院']:c='e3dfd3'
 if name=='学苑风味餐厅':c='a33c32';h=4.35
 slab(g,.14,c,h-.14)
 slab(g.buffer(.18,join_style=2),.15,'847669',.68)
 slab(g.buffer(.42,join_style=2),h,'faeedc',.48)
 slab(g.buffer(-.45),h+.49,'98968f',.12)
 p=list(g.exterior.coords)
 best=max(hypot(a-x,d-y) for (x,y),(a,d) in zip(p,p[1:]))
 door=False
 entrances=[p for p in doors if p.distance(g.boundary)<.57]
 for (x,y),(a,d) in zip(p,p[1:]):
  L=hypot(a-x,d-y)
  if L<3:continue
  ux=(a-x)/L;uy=(d-y)/L
  def pt(t,z,e=.09):return (x+t*ux+uy*e,y+t*uy-ux*e,z)
  def panel(l,r,z,u,color,e=.09):
   face([pt(l,z,e),pt(r,z,e),pt(r,u,e),pt(l,u,e)],color)
  k=max(1,int(L/3.35));w=L/k
  centers=sorted(set(round((p.x-x)*ux+(p.y-y)*uy,1) for p in entrances if p.distance(LineString([(x,y),(a,d)]))<.6))
  centers=[min(L-2.45,max(2.45,u)) for u in centers if L>=5]
  if not entrances and L>=best-.001 and L>8 and not door:centers=[L/2]
  for cent in centers:
   door=True;l=cent-2.3;r=l+4.6
   if name in ['学苑风味餐厅','教一楼','教二楼','行政办公楼','创新楼','综合食堂(新食堂)','学生1号公寓','学生2号公寓','学生3号公寓','学生4号公寓','学生5号公寓','学生6号公寓','学生7号公寓','学生8号公寓','学生9号公寓','学生11号公寓','学生12号公寓','学生13号公寓']:
    place,R,bar,letters,P=_street_tools
    place(x+ux*cent,y+uy*cent,atan2(uy,ux))
    R(0,-2.15,3.35,6.4,.36,.83,'37485a')
    letters(name.split('(')[0],.57,.69,-2.36,3.77,'f5edd9')
    R(0,-3.3,.142,6.5,6.6,.018,'b9b6ac')
   panel(l,r,.2,3.25,'284457',.23)
   for a1 in [l,l+1.15,l+2.3,l+3.45,r]:panel(a1-.055,a1+.055,.2,3.25,'dfd6bf',.26)
   for t0 in [l-.36,r+.36]:slab(Point(*pt(t0,0,1.78)[:2]).buffer(.2,quad_segs=2),.14,'dfd3bd',3.17)
   slab(Polygon([pt(t0,0,e)[:2] for t0,e in [(l-.8,0),(r+.8,0),(r+.8,2.3),(l-.8,2.3)]]),3.29,'f3e8d6',.35)
  for j in range(n):
   z=1.11+3.5*j
   for i in range(k):
    if not j and any(abs((i+.5)*w-v)<3.3 for v in centers):continue
    mid=(i+.5)*w;u=w*(.32 if dorm else .37)
    panel(mid-u-.1,mid+u+.1,z-.12,z+2.08,'f3ebdb',.05)
    panel(mid-u,mid+u,z,z+1.95,random.choice(['45647a','325067','547189','3e596a','6f8389']),.083)
    panel(mid-.046,mid+.046,z,z+1.95,'d2d7d3',.12)
    panel(mid-u,mid+u,z+1.44,z+1.52,'ccd1ce',.13)
    if dorm and L>10 and i%2==0:
     panel(mid+u-.62,mid+u+.15,z-.56,z-.06,'d4d2ca',.19)
     for j1 in range(4):panel(mid+u-.56,mid+u+.06,z-.48+j1*.1,z-.44+j1*.1,'7f8586',.23)
   panel(0,L,z+2.17,z+2.39,'f4e7d4',.04)
  for a1 in [0,L-.34]:panel(a1,a1+.34,.85,h,'e7d6c0',.06)
 x,y=g.representative_point().coords[0]
 if name=='学苑风味餐厅':
  # Keep subsequent procedural scenery on its original random sequence.
  for _ in range(sum(max(1,int(hypot(a-x,d-y)/3.35)) for (x,y),(a,d) in zip(p,p[1:]) if hypot(a-x,d-y)>=3)):
   random.randrange(5)
 if g.area>350 and not gym and name!='学苑风味餐厅':
  slab(box(x-3,y-2,x+3,y+2),h+.62,'dbd7ca',2.2)
  slab(box(x-3.2,y-2.2,x+3.2,y+2.2),h+2.82,'f8efe1',.2)
  for k in range(3):
   a=x+5+k*2.5
   if g.contains(box(a-1,y-1,a+1,y+1)):
    slab(box(a-.9,y-.9,a+.9,y+.9),h+.62,'e2daca',1)
    slab(Point(a,y).buffer(.66,quad_segs=3),h+1.63,'636460')
 if gym:
  for a,d,w,l in [(184,-101,19,30),(231,-109,16,39)]:
   for i in range(24):
    def P(j,t):return (a+w*(j/12-1),d+t*l,h+.7+4*sin(pi*j/24))
    face([P(i,-1),P(i+1,-1),P(i+1,1),P(i,1)],'7ba3b1' if 10<=i<14 else ['efece3','d9dbd7'][i%2])
    for t0 in [-1,1]:face([P(i,t0),P(i+1,t0),(*P(i+1,t0)[:2],h+.5),(*P(i,t0)[:2],h+.5)],'b7c1c2')
 flush(name,'01 · 建筑')
def stands():
 slab(B[77][1],.14,'baada1',2.6)
 for k in range(12):
  x=136-k*.98
  slab(box(x-1,-309,x,-203),2.75,'e1d9cc',.53*(k+1))
  for j in range(7):
   y=-308+j*15
   slab(box(x-.86,y,x-.22,y+13),2.76+.53*(k+1),'5194ae' if j%2 else '42829d',.21)
 for j in range(10):slab(box(123,-309+j*11.6,123.55,-308.45+j*11.6),2.75,'ece6d9',11)
 slab(box(121,-310,131,-202),13.7,'f5f1e4',.48)
 flush('体育部与看台','02 · 体育')
def tree(x,y):
 r=random.uniform(2,3.85)
 slab(Point(x,y).buffer(.23,quad_segs=1),0,'73533e',r*1.9)
 c=random.choice(['50804b','6d9138','8daa48','417751','739545','afad39','42805e','729c49','839e39'])
 for j in range(4):
  a=j*2.094+r;R=r*(.79 if j<3 else .86);X=x+(.53*r*cos(a) if j<3 else 0);Y=y+(.53*r*sin(a) if j<3 else 0);Z=r*(random.uniform(1.54,1.94) if j<3 else 2.47)
  rings=[[(X+R*f*cos(i*pi/3+t+a),Y+R*f*sin(i*pi/3+t+a),Z+R*h) for i in range(6)] for f,h,t in [(.32,-.85,0),(1,-.14,.45),(.72,.68,0),(.25,1,.35)]]
  for l,u in zip(rings,rings[1:]):
   for i in range(6):face([l[i-1],l[i],u[i],u[i-1]],c)
  face(rings[-1],c);face(rings[0][::-1],c)


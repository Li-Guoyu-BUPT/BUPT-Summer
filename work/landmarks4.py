def landmark(t,g,name):
 if name not in ('未来学习大楼','科研楼','教三楼','教四楼'):return False
 white,trim,blue,ink,stone='f5f3ee','c8d0d2','4478a1','23394e','dbd6c9'
 def panel(a,b,z,h,c,depth=0):
  ax,ay=a;bx,by=b
  length=hypot(bx-ax,by-ay)
  if length<.001:return
  dx,dy=(by-ay)*depth/length,(ax-bx)*depth/length
  face([(ax+dx,ay+dy,z),(bx+dx,by+dy,z),(bx+dx,by+dy,z+h),(ax+dx,ay+dy,z+h)],c)
 def seg(a,b,d,z,h,c):
  slab(LineString([a,b]).buffer(d/2,cap_style=2),z,c,h)
 def grid(a,b,z,h,k,m,clr='467494',step=.05):
  def q(t):return tuple(x+(y-x)*t for x,y in zip(a,b))
  panel(a,b,z,h,clr,step)
  for j in range(m):
   panel(a,b,z+h*j/m,.095,ink,step+.016)
   panel(a,b,z+h*(j+.65)/m,.052,trim,step+.016)
  for i in range(k):
   panel(q(i/k),q(i/k+.075/hypot(a[0]-b[0],a[1]-b[1])),z,h,ink,step+.024)
 def edges(p):
  q=list(orient(p).exterior.coords)
  for a,b in zip(q,q[1:]):
   L=math.dist(a,b)
   if L>1:yield a,b,L
 def roof(p,h):
  slab(p.buffer(.22,join_style=2),h,white,.55)
  slab(p.buffer(-.46),h+.56,'949c9d',.09)
 def cooling(x,y,z):
  slab(box(x-4,y-2,x+4,y+2),z,trim,1.6)
  for i in (-2.55,0,2.55):
   for r,col,k in [(1.12,ink,0),(.85,'657278',.1),(.26,stone,.2)]:slab(Point(x+i,y).buffer(r,quad_segs=3),z+1.6+k,col,.1)
 def portal(center,direction,scale=1,c='6d493f'):
  x,y=center;a,d=direction
  def P(u,v):return (x+scale*(a*u+d*v),y+scale*(d*u-a*v))
  def R(l,r,b,f,z,h,col):slab(Polygon([P(l,b),P(l,f),P(r,f),P(r,b)]),z,col,h)
  for j in range(5):tread(Polygon([P(u,v) for u,v in [(-5.4,-.1),(5.4,-.1),(5.4,4-j*.38),(-5.4,4-j*.38)]]),.15,'cfc8bb',.13+.125*j)
  R(-4,4,-.2,1,.78,3.5,c)
  for i in (-3.5,3.5):
   R(i-.55,i+.55,.8,1.42,.78,3.9,c)
   R(i-.49,i+.49,1.42,1.45,2.15,.52,'c99b56')
  R(-4.55,4.55,.15,2.3,4.18,.5,c)
  R(-4.6,4.6,.15,2.35,4.68,.12,stone)
  for j in range(-3,3):
   u=j*.94
   panel(P(u,1),P(u+.89,1),.8,3,'213442',.055)
   panel(P(u,1),P(u+.065,1),.8,3,trim,.08)
   panel(P(u,1),P(u+.89,1),3.17,.07,trim,.08)
   l=u+(.12 if j%2 else .79)
   seg(P(l,1.13),P(l,1.21),.05,1.68,.68,'dbbe83')
 if name=='教四楼':
  h=15.6;wall='c89e81';tile='a45034'
  slab(g,.13,wall,h-.13)
  slab(g.buffer(.09,join_style=2),.14,'80796e',.74)
  slab(g.buffer(.42,join_style=2),h-.26,'efe3ce',.28)
  def P(u,v):return (-142+u-.031*v,-101+.031*u+v)
  def pitch(x,y,w,l,rise,rot=False):
   def A(u,v,z):
    p=P(x-v,y+u) if rot else P(x+u,y+v)
    return (*p,z)
   for i in [-1,1]:
    a=A(-l,0,h+rise);d=A(l,0,h+rise);e=A(l,i*w,h);f=A(-l,i*w,h)
    face([a,d,e,f][::i],tile)
    face([f,e,A(l,i*w,h-.26),A(-l,i*w,h-.26)][::i],'7b4533')
    face([A(i*l,-w,h),A(i*l,w,h),A(i*l,0,h+rise)][::i],wall)
    for j in range(1,13):
     v=i*w*j/13;z=h+rise*(1-j/13)+.02
     face([A(-l,v,z),A(l,v,z),A(l,v+.055*i,z),A(-l,v+.055*i,z)][::i],'ca7450')
   seg(A(-l,0,0)[:2],A(l,0,0)[:2],.22,h+rise,.17,'75382e')
  pitch(0,-4,10.75,53,3.4)
  pitch(-54.8,0,9.5,19.8,3.8,True)
  pitch(54,0,10.7,19.8,3.8,True)
  pitch(0,-7,8.35,9.25,4.2,True)
  for a,d,L in edges(g):
   if L<3:continue
   def Q(u,v=0):return (a[0]+(d[0]-a[0])*u/L+(d[1]-a[1])*v/L,a[1]+(d[1]-a[1])*u/L-(d[0]-a[0])*v/L)
   k=max(1,round(L/3.4))
   for j in range(4):
    z=1.42+j*3.73
    for i in range(k):
     u=L*(i+.5)/k
     if Q(u)[1]<-111 and abs(Q(u)[0]+142)<7.8:continue
     panel(Q(u-.94),Q(u+.94),z-.1,2.25,'e1dac9',.056)
     grid(Q(u-.84),Q(u+.84),z,2.04,2,1,'43596a',.09)
     seg(Q(u-1,.13),Q(u+1,.13),.28,z-.14,.12,stone)
     if (i+j*3)%5==1:
      seg(Q(u+.24,.23),Q(u+1.13,.23),.42,z-.75,.6,'e1ddd3')
      for k1 in range(5):panel(Q(u+.32),Q(u+.97),z-.65+.083*k1,.044,'787c7e',.46)
  slab(Polygon([P(-8.32,-16.24),P(8.32,-16.24),P(8.32,-12),P(-8.32,-12)]),.14,wall,h-.14)
  for u in (-5.6,-2.25,0,2.25,5.6):
   for j in range(3):grid(P(u-.68,-16.3),P(u+.68,-16.3),5.1+j*3.72,2.13,2,1,'304454')
  for u in (-3.4,-1.12,1.12,3.4):seg(P(u,-16.2),P(u,-16.87),.72,4.5,9.9,wall)
  for i in range(4):seg(P(-7+4*i,-5.3),P(-7+4*i,-4.6),.65,h+1,2.36,wall)
  portal(P(0,-16.4),(1,.031),1.1)
 elif name=='未来学习大楼':
  def pt(u,v):return (34.1-v+.027*u,-175.6-u-.027*v)
  def rect(l,r,a,b,z,h,c):slab(Polygon([pt(l,a),pt(r,a),pt(r,b),pt(l,b)]),z,c,h)
  h=57.2
  rect(-25,25,-15,15,.1,h-.1,white)
  rect(-27,27,-12,12,.1,h-4.1,white)
  for side in (-1,1):
   def P(u,v):return pt(u*side,v*side)
   grid(P(-2.65,15),P(2.65,15),.18,h-.18,6,15,'34628a')
   for j in (-1,1):
    l,r=sorted((j*2.7,j*22.7))
    grid(P(l,15),P(r,15),.2,h-.2,15,15,'385b7e')
    for i in range(6):
     u=l+4*i
     seg(P(u,14.95),P(u,15.95),1.15,.1,h+.9,white)
     if i<5:
      for m in range(3,15):panel(P(u+.55,15.1),P(u+3.45,15.1),m*3.8,1.25,trim)
    seg(P(l-.6,15.45),P(r+.6,15.45),1.25,h,1.1,white)
   grid(P(27,11),P(27,-11),.2,h-4.3,12,14)
   for i in range(7):seg(P(26.9,-11+i*3.66),P(27.55,-11+i*3.66),.8,.15,h-4,white)
  roof(Polygon([pt(-25,-15),pt(25,-15),pt(25,15),pt(-25,15)]),h)
  rect(-10,10,-7,7,h+.65,2.8,stone)
  for i in [-16,16]:cooling(34,-175+i,h+.65)
  slab(g,.1,white,13.5)
  for a,d,L in edges(g):
   grid(a,d,.3,13.25,max(2,round(L/1.5)),4)
  roof(g,13.6)
  def curve(t,ofs=0):return pt(t,17.4+10.1*(abs(t)/34)**2+ofs)
  for i in range(-8,8):
   l=i*4.25;r=l+4.25
   a,d=curve(l),curve(r);top=13.7+4.4*((i+.5)/8)**2
   grid(a,d,.2,top,4,4,'345b78')
   seg(curve(l,.5),curve(l,-.3),1.45,.12,top,white)
   seg(curve(l-.1,.4),curve(r+.1,.4),1.8,top,.76,white)
   face([(*a,top),(*d,top),(*pt(r,14),13.7),(*pt(l,14),13.7)][::-1],stone)
   for w in [3.86,7.8,11.6]:
    panel(a,d,w,.72,'778e9a',.09)
   if -4<=i<4:seg(curve(l-.1,2.1),curve(r+.1,2.1),4.6,4.7,.58,white)
  for j in (-1,1):
   seg(curve(j*34),pt(31*j,15),1,.1,18,white)
   for i in [7,13]:seg(curve(i*j,3),curve(i*j,3.5),.5,.1,4.6,trim)
  for i in range(6):tread(Polygon([pt(u,v) for u,v in [(-12,17),(12,17),(12,24-i*.48),(-12,24-i*.48)]]),.22,stone,.122+i*.119)
  for k in (-1,1):
   for i in range(3):
    u=k*(14.8+i*3.65)
    rect(u-1.72,u+1.72,23.3,25.65,.2,.76,'d3d0c6')
    rect(u-1.63,u+1.63,23.45,25.5,.96,.56,'517647')
   for i in range(5):
    p=pt(k*(8+i*.98),25.8)
    slab(Point(p).buffer(.098,quad_segs=3),.21,trim,.71)
    slab(Point(p).buffer(.104,quad_segs=3),.84,'c6a161',.052)
  for j in range(-6,6):
   u=1.2*j+.12
   panel(pt(u,19),pt(u+1.02,19),1,2.91,'1d364b',.05)
   panel(pt(u-.06,19),pt(u+.003,19),1,3.42,trim,.09)
   seg(pt(u+(.1 if j%2 else .92),19.11),pt(u+(.1 if j%2 else .92),19.19),.049,1.73,.96,white)

  for i in range(-3,3):grid(pt(i*2.4,18.7),pt((i+1)*2.4,18.7),.82,3.7,2,1,ink)
 else:
  science=name=='科研楼';n=12 if science else 8;h=n*3.85
  slab(g,.1,'dfddd4' if science else 'd7dde0',h-.1)
  roof(g,h)
  for a,d,L in edges(g):
   def Q(u,v=0):return (a[0]+(d[0]-a[0])*u/L+(d[1]-a[1])*v/L,a[1]+(d[1]-a[1])*u/L-(d[0]-a[0])*v/L)
   if L<3:continue
   k=max(1,round(L/3.85))
   for m in range(n-4 if science else n):
    z=3.85*m+.98
    if not science and L>13:
     panel(a,d,z-.21,2.68,ink,.042)
     seg(Q(0,.17),Q(L,.17),.55,z-.34,.19,white)
    for i in range(k):
     l=L*(i+.105)/k;r=L*(i+.895)/k
     grid(Q(l),Q(r),z,2.13,3,1,['44657d','405b70','4b6c86'][(i*17+m)%3],.07)
   if science:
    seg(Q(0,.46),Q(L,.46),1.28,h-15.4,15.6,white)
    for i in range(max(1,round(L/10))):
     w=L/max(1,round(L/10));grid(Q(i*w+.4),Q((i+1)*w-.4),h-14.6,14,6,5,'668fae',1.15)
    seg(Q(0,1),Q(L,1),.16,h+.35,.2,'866352')
    for i in range(k):seg(Q(i*L/k,.94),Q(i*L/k,1.07),.1,h+.15,.4,ink)
   elif L>13:
    for i in range(0,k+1,3):seg(Q(i*L/k,-.08),Q(i*L/k,.67),.76,.12,h,white)
  if science:
   portal((76,100.12),(.999,.035),1.44,'6d7781')
   for x,y in [(62,148),(126,148)]:
    slab(box(x-2.6,y-6,x+2.6,y+6),h+.5,white,4.9)
   for i in range(18):
    seg((61.3,136.65),(63.3,136.73),.28,4+i*1.54,.76,'8b847c')
   slab(box(65,140,79,161),h+.65,white,3.2)
   cooling(101,150,h+.65);cooling(75,118,h+.65)
  else:
   portal((-136,-250.1),(-1,-.018),1.7,'7d9198')
   for i in range(4):
    x=-147+i*5.3
    seg((x,-251),(x,-249.65),.79,.25,h+.35,trim)
    grid((x+4.73,-250.04),(x+.47,-250.04),5,h-5,4,7,'285878',.07)
   for i in range(13):
    x=-153+i*2.42
    seg((x,-257),(x,-247),.21,h+2.62,.2,ink)
    seg((x,-251),(x,-250.65),.21,h,2.62,ink)
   for y in (-248,-251,-255):seg((-153,y),(-124,y),.22,h+2.52,.2,ink)
   for x,y in [(-151,-263),(-89,-263),(-175,-285)]:cooling(x,y,h+.65)
   for x,y,r in [(-163,-257,12),(-131,-284,12.8)]:
    slab(Point(x,y).buffer(r,quad_segs=9),.15,'ded0b9',h)
    for i in range(36):
     def arc(j,dr=0):return (x+(r+dr)*cos(j*pi/18),y+(r+dr)*sin(j*pi/18))
     for m in range(n):grid(arc(i),arc(i+1),.98+3.85*m,2.06,2,1,'7092a5')
     seg(arc(i,1.65),arc(i+1,1.65),.35,h+2.26,.26,ink)
     if i%2==0:seg(arc(i),arc(i,1.7),.19,h+2.19,.19,ink);seg(arc(i),arc(i,.13),.16,h,2.3,ink)
    roof(Point(x,y).buffer(r,quad_segs=9),h+.15)
 flush(name,'01 · 建筑')
 return True




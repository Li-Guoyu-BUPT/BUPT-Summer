def equipment():
 for t,p in ways:
  if t.get('leisure')!='pitch' or t.get('sport')!='basketball':continue
  g=Polygon(p).buffer(0)
  if not camp.contains(g) or g.area<100:continue
  a,d,e,f=g.bounds
  x,y=g.centroid.coords[0]
  for k in [-1,1]:
   def pt(i,j,z):
    if f-d>e-a:return (x+i,y+k*((f-d)/2-j),z)
    return (x+k*((e-a)/2-j),y+i,z)
   def block(i,j,w,l,z,h,c):
    slab(Polygon([pt(i+u*w/2,j+v*l/2,0)[:2] for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]),z,c,h)
   block(0,.35,1.1,.65,.24,.36,'254953')
   block(0,.35,.21,.21,.59,3.34,'177257')
   block(0,1,.15,1.5,3.7,.16,'227b63')
   for u in [-.9,.9]:block(u,1.8,.06,.11,3.06,1.1,'d6e6e2')
   for z1 in [3.06,4.1]:block(0,1.8,1.86,.11,z1,.055,'d6e6e2')
   slab(Polygon([pt(u,v,0)[:2] for u,v in [(-2.2,1),(2.2,1),(2.2,5),(-2.2,5)]]),.245,'78a5c9')
   for rad,offset in [(1.77,5),(6.1,1.8)]:
    for ix in range(22):
     line([pt(rad*cos(ang*pi/22),offset+rad*sin(ang*pi/22),0)[:2] for ang in [ix,ix+1]],.085,.267,'f2f4f6')
   for i in [-.31,.31]:block(i,1.87,.044,.036,3.31,.46,'ac4f33')
   for z in [3.31,3.76]:block(0,1.87,.66,.036,z,.04,'ac4f33')
   for j in range(14):
    def rim(k,r):return pt(r*cos(k*tau/14),2.14+r*sin(k*tau/14),3.31)
    face([rim(j,.23),rim(j,.28),rim(j+1,.28),rim(j+1,.23)],'c74e28')
   for i in [-2.2,2.2]:line([pt(i,j,.25)[:2] for j in (1,5)],.1,.26,'eeeeee')
   line([pt(-2.2,5,0)[:2],pt(2.2,5,0)[:2]],.1,.26,'eeeeee')
 for y in [-304,-200]:
  for x in [185.34,192.66]:slab(Point(x,y).buffer(.09,quad_segs=2),.38,'fffafa',2.44)
  slab(box(185.25,y-.09,192.75,y+.09),2.82,'fffafa',.18)
 flush('球架与球门','02 · 体育')
equipment()

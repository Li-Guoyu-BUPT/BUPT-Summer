def vicinity():
    rng=random.Random(159)
    ring=camp.buffer(260).difference(camp.buffer(1))
    slab(camp.buffer(275),-.11,'778169')
    rows=[];blocks=[];asphalt=[]
    for t,coords in json.load(open('work/nearby.json')):
        p=[geo(*v) for v in coords]
        if 'building' in t and len(p)>3:
            g=Polygon(p).buffer(0).simplify(.7)
            if g.geom_type!='Polygon' or not ring.contains(g.representative_point()) or g.area<50 or g.intersects(camp):continue
            blocks.append(g)
            n=t.get('building:levels','')
            n=min(25,int(n)) if n.isdigit() else (rng.choice([5,6,8,11,15]) if g.area>400 else 3)
            slab(g,-.1,rng.choice(['b6b7b0','c0b5a0','afa69b','d6cabe']),n*3.12)
            pts=list(orient(g).exterior.coords)
            for (x,y),(a,d) in zip(pts,pts[1:]):
                L=hypot(a-x,d-y)
                if L<5 or g.distance(camp)>140:continue
                def P(s,h):return (x+(a-x)*s+(d-y)*.15/L,y+(d-y)*s-(a-x)*.15/L,h)
                for j in range(n):
                    h=j*3.12+1
                    face([P(.075,h),P(.925,h),P(.925,h+1.4),P(.075,h+1.4)],'657784')
        elif len(p)>1:
            w={'trunk':11,'primary':10,'secondary':8,'tertiary':7,'service':4,'residential':5}.get(t.get('highway'),0)
            if t.get('waterway'):w=15
            if not w:continue
            road=LineString(p).intersection(ring)
            if road.is_empty:continue
            g=road.buffer(w/2);asphalt.append(g)
            slab(g,.008 if w>5 else -.02,'64888d' if t.get('waterway') else '777979')
            if w>=7 and road.geom_type=='LineString':
                for j in range(5,int(road.length),11):
                    u=road.interpolate(j);v=road.interpolate(j+1)
                    line([(u.x,u.y),(v.x,v.y)],.15,.03,'e0d8ba')
                    if j%22==5:rows.append((u.x+(v.y-u.y)*(w/2+1),u.y-(v.x-u.x)*(w/2+1)))
    avoid=unary_union(blocks+asphalt).buffer(.8)
    for x,y in rows:
        if not (-215<y<-163 and x<-222) and not (-76<y<-24 and x>235) and camp.distance(Point(x,y))<90 and not avoid.contains(Point(x,y)):tree(x,y)
    flush('Surroundings','06 · 街区参照')
    o=b.data.objects['Surroundings'];o.hide_render=True;o.hide_viewport=True
vicinity()


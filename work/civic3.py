def civic(g,name):
    if name not in ['图书馆','科学会堂','学生活动中心','学生10号公寓','校医院']:return False
    g=orient(g.simplify(.55))
    n,h,c={'图书馆':(4,4.1,'eae7d9'),'科学会堂':(2,6.25,'b44631'),'学生活动中心':(2,4.2,'a8462b'),'学生10号公寓':(15,3.15,'dbd9d0'),'校医院':(3,3.7,'e8e4da')}[name]
    H=h*n
    slab(g,.14,c,H)
    slab(g.buffer(.28,join_style=2),H+.14,'f4eee2',.56)
    slab(g.buffer(-.45),H+.71,'96989b',.1)
    for ring in [g.exterior,*g.interiors]:
        p=list(ring.coords)
        for (x,y),(a,d) in zip(p,p[1:]):
            L=hypot(a-x,d-y)
            if L<2.6:continue
            dx,dy=(a-x)/L,(d-y)/L
            def P(u,z,w):return (x+dx*u+dy*w,y+dy*u-dx*w,z)
            def panel(l,r,b,t,w,col):
                face([P(l,b,w),P(r,b,w),P(r,t,w),P(l,t,w)],col)
            def beam(l,r,b,t,w,col):
                slab(Polygon([P(u,0,v)[:2] for u,v in [(l,0),(r,0),(r,w),(l,w)]]),b,col,t-b)
            hall=name=='科学会堂'
            front=(name=='图书馆' and dy<-.9 and L>60) or (hall and abs(dy)>.9 and L>34) or (name=='学生10号公寓' and dx>.9 and L>55) or (name=='校医院' and dx<-.8 and L>15)
            if hall and not front:
                beam(0,L,H-2,H+.25,.35,'e7e6df')
                continue
            count=max(1,round(L/(3.4 if name!='学生活动中心' else 4.3)))
            w=L/count
            for k in range(count):
                l=k*w;r=l+w;m=(l+r)/2
                if hall:
                    if 4<m<L-4:
                        panel(l,r,.2,H-1,.12,'364c56')
                        for j in range(6):panel(l,r,1+j*1.8,1.09+j*1.8,.19,'1d2f38')
                        beam(l,l+.2,.2,H-1,.45,'8d4635')
                    continue
                for j in range(n):
                    z=j*h+.98
                    if front and abs(m-L/2)<4 and j==0:continue
                    u=w*(.39 if name=='图书馆' else .31)
                    if name=='学生活动中心':u=.85
                    panel(m-u-.12,m+u+.12,z-.14,z+h-.88,.08,'faf6ef')
                    panel(m-u,m+u,z,z+h-1.02,.11,['456377','314952','647b85','516875'][(k*7+j*13)%4])
                    for v in [m-u/3,m+u/3]:panel(v-.04,v+.04,z,z+h-1,.15,'d7dbd7')
                    panel(m-u,m+u,z+h-1.66,z+h-1.58,.15,'d8d9d5')
                if name in ['图书馆','学生活动中心']:beam(l,l+.24,.2,H,.57,'f2ede3' if name=='图书馆' else 'ba5536')
            if hall:
                for l in [0,L-3]:beam(l,l+3,.16,H,1.1,'ebece8')
                beam(0,L,H-1.55,H+.4,1.1,'ecece7')
            if front:
                m=L/2
                place,R,bar,letters,coord=_street_tools
                place(x+m*dx,y+m*dy,atan2(dy,dx))
                R(0,-2.99,3.76,11.8,.44,.95,'efece2' if name=='图书馆' else '3b505d')
                letters(name,.72,.95,-3.23,4.25,'458dc4' if name=='图书馆' else 'ffedd2')
                slab(Polygon([P(k,0,v)[:2] for k,v in [(m-6,0),(m+6,0),(m+6,10),(m-6,10)]]),.154,'c5beb2')
                panel(m-5,m+5,.14,3.75,.64,'243e50')
                for j in range(-4,5):panel(m+1.18*j-.055,m+1.18*j+.055,.15,3.75,.69,'bcc6c5')
                for i in [-1,1]:beam(m+i*4.6-.21,m+i*4.6+.21,.2,3.87,2.6,'b9b9b1')
                beam(m-6,m+6,3.75,4.32,3.15,'dddcd1')
            if name=='校医院' and front:
                panel(L/2-.24,L/2+.24,5,7,.6,'c73134');panel(L/2-1,L/2+1,5.76,6.24,.61,'c73134')
    if name=='学生活动中心':
        a,d,e,f=g.bounds
        for v in [a,e]:face([(v,d,H+.8),(v,f,H+.8),((a+e)/2,f-3,H+4),((a+e)/2,d+3,H+4)],'55575a')
        for y,j in [(d,3),(f,-3)]:face([(a,y,H+.8),(e,y,H+.8),((a+e)/2,y+j,H+4)],'676667')
    flush(name,'01 · 建筑')
    return True
def grounds():
    for t,p in ways:
        if len(p)<4 or p[0]!=p[-1]:continue
        g=Polygon(p).buffer(0)
        if not camp.contains(g.representative_point()):continue
        if t.get('amenity') in ['parking','bicycle_parking']:
            g=g.difference(unary_union([q for _,q in B]))
            slab(g,.095,'99978e');obs.append(g)
        if t.get('name')=='时光广场':
            obs.append(g);slab(g,.137,'d4cfc1')
            for y in [-51,-49,-47]:
                for x in [-56,-41]:slab(box(x,y,x+6,y+.8),.14,'b6ad99',.55)
            for x in [-59,-34]:
                for y in [-51,-43]:
                    tree(x,y);extraTrees.append((x,y))
        if t.get('name')=='小松林':
            obs.append(g)
            for x in range(-60,-42,5):
                for y in range(16,40,6):
                    tree(x,y);extraTrees.append((x,y))
    flush('时光广场 · 小松林 · 停车区','03 · 场地')
extraTrees=[]
grounds()

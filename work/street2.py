"""Street features. Dimensions in metres. West gate reference https://vi.bupt.edu.cn/info/1102/1055.htm"""
def street_scene():
    from shapely.affinity import affine_transform
    from shapely.prepared import prep
    from fontTools.ttLib import TTFont
    from fontTools.pens.basePen import BasePen
    from mathutils.geometry import tessellate_polygon
    import random
    rng=random.Random(52)
    group='05 · 校园街景'
    dark='344755'; brass='cea464'; gold='ffdc83'; cream='efdcc0'; trim='c8b296'
    def place(x,y,a):
        nonlocal X,Y,U,W
        X,Y,U,W=x,y,cos(a),sin(a)
    X=Y=U=W=0
    def P(x,y,z):return (X+x*U-y*W,Y+x*W+y*U,z)
    def rect(x,y,z,w,d,h,c):
        q=[P(x+a*w/2,y+b*d/2,z) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
        r=[(a,b,z+h) for a,b,_ in q]
        face(q[::-1],c);face(r,c)
        for i in range(4):face([q[i-1],q[i],r[i],r[i-1]],c)
    def bar(a,d,r,c):
        A=Vector(P(*a));D=Vector(P(*d));v=(D-A).normalized()
        j=v.orthogonal().normalized()*r;k=v.cross(j)
        q=[A+j,A+k,A-j,A-k];p=[D+j,D+k,D-j,D-k]
        for i in range(4):face([q[i-1],q[i],p[i],p[i-1]],c)
        face(q[::-1],c);face(p,c)
    class Glyph(BasePen):
        def __init__(self,gs):
            super().__init__(gs);self.contours=[]
        def _moveTo(self,p):self.contours.append([p])
        def _lineTo(self,p):self.contours[-1].append(p)
        def _qCurveToOne(self,c,p):
            a=self.contours[-1][-1]
            for t in (.333,.666,1):self._lineTo(tuple((1-t)**2*x+2*(1-t)*t*y+t*t*z for x,y,z in zip(a,c,p)))
    fontfile=os.environ.get('BUPT_FONT','C:/Windows/Fonts/simkai.ttf')
    font=TTFont(fontfile);gs=font.getGlyphSet();cmap=font.getBestCmap()
    def letters(word,height,spacing,depth,base,col):
        for i,ch in enumerate(word):
            if ch==' ':continue
            pen=Glyph(gs);gs[cmap[ord(ch)]].draw(pen)
            loops=[[Vector((x,y,0)) for x,y in q] for q in pen.contours if len(q)>2]
            coords=sum(loops,[])
            x0=(min(p.x for p in coords)+max(p.x for p in coords))*.5
            y0=(min(p.y for p in coords)+max(p.y for p in coords))*.5
            f=height/font['head'].unitsPerEm
            from shapely.ops import triangulate
            glyph=Polygon()
            for ring in loops:
                glyph=glyph.symmetric_difference(Polygon([(p.x,p.y) for p in ring]).buffer(0))
            glyph=glyph.simplify(3)
            for poly in getattr(glyph,'geoms',[glyph]):
                poly=orient(poly)
                contours=[[Vector((p[0],p[1],0)) for p in list(ring.coords)[:-1]] for ring in [poly.exterior,*poly.interiors]]
                pts=sum(contours,[])
                for tri in tessellate_polygon(contours):
                    q=[pts[j] if isinstance(j,int) else j for j in tri]
                    if (q[1]-q[0]).cross(q[2]-q[0]).z<0:q.reverse()
                    face([P((i-(len(word)-1)*.5)*spacing+(p.x-x0)*f,depth,base+(p.y-y0)*f) for p in q],col)
    gate=-pi/2+.039
    place(-232,-191.05,gate)
    def G(x,y,z,w,d,h,c):rect(x,y,z,w,d,h,c)
    G(0,-9,.045,25,29,.125,'888783')
    G(0,-4,.17,22,1,.012,'d7c8ad')
    for i in range(-8,9):G(i*1.26,-6.9,.17,.51,3.4,.015,'f4edda')
    for side in (-1,1):
        G(12*side,-8,.17,2.5,24,.14,'b3aa96')
        G(12*side,-8,.31,2.15,23,.36,'71833e')
        for i in range(22):
            G(side*(12+rng.uniform(-.65,.65)),i-18,.67,.55,.62,rng.uniform(.07,.19),rng.choice(['cf5747','9da747','f8b94b']))
        for col in (5.15,10.15):
            for row in (0,3):
                x=side*col
                for j in range(8):
                    G(x,row,.17+j*.83,1.42,1.38,.83,cream if j%2 else 'eddbc3')
                    if j:G(x,row,.17+j*.83-.014,1.425,1.385,.018,trim)
                G(x,row,6.81,1.56,1.54,.14,trim)
                G(x,row,6.95,1.55,1.54,.68,'e3cdb2')
                G(x,row,7.63,1.72,1.62,.8,cream)
            G(x,1.5,6.94,1.2,3,.6,trim)
        for col in (5.15,10.15):
            for row in (0,3):
                x=side*col
                G(x,row,.17,1.55,1.52,.7,'877e78')
                G(x,row,.87,1.49,1.47,.13,'b4a490')
                G(x,row,1,1.47,1.46,.09,'a7947e')
                G(x,row,6.72,1.61,1.59,.1,'c0aa92')
                G(x,row-0.78,7.02,1.19,.05,.54,'fff1da')
                for k in (-1,1):G(x+k*.615,row-.70,1.15,.05,.045,5.49,'f5e7d3')
        # Short return walls and matching openwork side bays.
        for row in (0,3):
            G(side*11.58,row,1.4,1.54,.14,.12,'4b4d49')
            for k in range(10):G(side*(10.94+.15*k),row,.18,.046,.046,1.33,'4b4d49')
        G(side*11.6,1.5,.18,1.3,3.2,.25,'a89e8f')
        G(side*5.15,-.70,2.24,1.08,.075,.64,'194787')
        G(side*5.15,-.741,2.37,.75,.015,.025,'fff5d4')
        G(side*10.9,1.5,.17,.26,3,6.6,trim)
    for row in (0,3):
        G(0,row,6.98,21,.98,.54,'dfc9aa')
        for i in range(-28,29):G(i*.35,row,7.52,.16,.56,.8,'ceb89a')
    G(0,1.5,8.30,22.34,4.68,.28,'b19b80')
    G(0,1.5,8.58,22.82,5,.26,cream)
    G(0,1.5,8.84,23,5.36,.16,trim)
    G(0,1.5,9,22.62,4.91,.68,'f1dcc2')
    G(0,1.5,9.68,22.92,5.22,.09,'9f8b79')
    G(0,1.5,9.77,23.12,5.32,.13,'fff1db')
    for i in range(-7,8):
        G(i*1.45,-.94,8.22,.21,.23,.12,'785942')
        G(i*1.45,-.94,8.20,.165,.17,.021,'ffce79')
    G(0,1.5,9.59,23.03,5.27,.08,'d6c4ac')
    for k in range(-5,6):
        for row in (-.964,3.964):G(k*1.92,row,9.01,.019,.02,.56,'c2ac92')
    for rev in (0,1):
        place(-232,-191.05,gate+rev*pi)
        d=-.72-rev*3
        G(0,d+.15,7.49,8.5,.14,.087,'9f8262')
        G(0,d+.15,7.92,8.5,.14,.087,'9f8262')
        letters('北京邮电大学',1.12,1.38,d,7.59,'745337')
        letters('北京邮电大学',1.12,1.38,d-.038,7.62,gold)
    flush('西门 · 北京邮电大学',group)
    blocked=[box(-256,-205,-222,-177)]
    def lamp():
        rect(0,0,.08,.43,.43,.27,'818687')
        rect(0,0,.35,.24,.24,.73,dark)
        rect(0,0,1.08,.19,.19,.10,brass)
        rect(0,0,1.18,.12,.12,4.47,dark)
        rect(0,-.67,5.5,.11,1.35,.1,dark)
        rect(0,-1.27,5.44,.37,.91,.15,dark)
        rect(0,-1.27,5.392,.31,.77,.048,'ffeab8')
        bar((0,0,4.89),(0,-.86,5.54),.055,dark)
    def bench():
        for i in (-1,1):
            rect(.79*i,0,.07,.11,.52,.44,dark)
            rect(.79*i,.221,.51,.075,.075,.51,dark)
        for i in range(4):
            rect(0,-.21+i*.134,.51,1.99,.118,.072,'b16b3b')
        for i in range(3):rect(0,.16,.64+i*.137,1.99,.06,.117,'c5874c')
        for i,c in enumerate(['287f84','355b85']):
            rect(1.68+i*.47,0,.08,.425,.45,.95,c)
            rect(1.68+i*.47,-.23,.83,.32,.02,.128,'1e313b')
            rect(1.68+i*.47,0,1.03,.45,.48,.073,dark)
    def bike(x):
        color=rng.choice(['f9c041','37aad7','26b499','efa044'])
        for y in (-.55,.55):
            q=[(0,y+.325*cos(j*pi/8),.51+.325*sin(j*pi/8)) for j in range(16)]
            for i in range(16):
                a,d=q[i-1],q[i]
                pts=[P(x+t,Y,Z) for t,Y,Z in [(-.032,a[1],a[2]),(-.032,d[1],d[2]),(.032,d[1],d[2]),(.032,a[1],a[2])]]
                face(pts,'222c33');face(pts[::-1],'222c33')
                for sgn in (-1,1):
                    tri=[P(x+sgn*.029,Y*scale+(1-scale)*y,Z*scale+(1-scale)*.51) for (xx,Y,Z),scale in [(a,1),(d,1),(d,.87),(a,.87)]]
                    face(tri if sgn==1 else tri[::-1],dark)
        for a,d in [((-.55,.51),(-.1,.42)),((-.1,.42),(.55,.51)),((-.55,.51),(-.37,1.17)),((-.15,1.02),(-.1,.42)),((-.15,.92),(.55,.51)),((-.43,.82),(-.1,.62))]:
            bar((x,*a),(x,*d),.036,color)
        rect(x,-.37,1.17,.55,.046,.042,dark)
        rect(x,-.15,1.02,.18,.25,.06,dark)
        rect(x,-.61,.92,.3,.3,.21,color)
    roads=[];avoid=[g for t,g in B]+[box(133,-346,243,-164)]+blocked
    for t,p in ways:
        if 'highway' in t:
            ln=LineString(p);w=2.5 if t['highway'] in ('pedestrian','service') else 1.25
            avoid.append(ln.buffer(w))
            if w>2:roads.append(ln)
        if t.get('leisure')=='pitch' and len(p)>2:avoid.append(Polygon(p).buffer(0))
    avoid.extend([LineString([(-233,-191),(10,-177.635)]).buffer(6.6),box(240,-68,258,-34)])
    free=prep(camp.buffer(-1).difference(unary_union(avoid)))
    points=[];nb=nc=0
    for ln in sorted(roads,key=lambda g:-g.length):
        for j in range(11,int(ln.length)-3,26):
            p=ln.interpolate(j);q=ln.interpolate(j+1)
            a=atan2(q.y-p.y,q.x-p.x)+(pi if j%52>26 else 0)
            x=p.x-3.29*sin(a);y=p.y+3.29*cos(a)
            if not free.contains(Point(x,y)) or any(hypot(u-x,v-y)<14 for u,v in points):continue
            place(x,y,a);lamp();points.append((x,y))
            if len(points)%2 and free.contains(Polygon([P(i,k,0)[:2] for i,k in [(1,-.45),(6,-.45),(6,2.1),(1,2.1)]])):
                place(*P(2.3,.12,0)[:2],a)
                if nc<8 and len(points)%4==1:
                    rect(1.1,.58,.081,4,2.47,.087,'bbb5a6')
                    for i in range(4):bike(i*.86)
                    nc+=1
                else:bench();nb+=1
                blocked.append(Point(*P(1,.5,0)[:2]).buffer(2.2))
            elif len(points)%3==0:
                rect(.44,0,4.49,1.05,.08,.055,brass)
                rect(.49,0,3,.71,.035,1.49,'215483')
                rect(.49,0,3.06,.72,.04,.082,brass)
                for i in range(3):rect(.49,0,3.5+i*.14,.16+i*.115,.042,.054,cream)
    flush('校园路灯 · 旗帜 · 座椅 · 分类桶 · 单车',group)
    if 'obs' in globals():obs.extend(blocked)
    print('Street',len(points),nb,nc)
    return place,rect,bar,letters,P
_street_tools=street_scene()

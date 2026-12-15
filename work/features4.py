def fountain():
    x,y=-15.7,-180.3
    # Photograph 1057: continuous paving, inset dark band and perimeter perforations.
    slab(box(-52,-211,11,-143),.21,'d6d1c9')
    for i in range(1,51):
        u=-52+i*1.24
        line([(u,-211),(u,-143)],.019,.218,'aea9a4')
    for i in range(1,55):
        v=-211+i*1.24
        line([(-52,v),(11,v)],.02,.219,'aea9a4')
    for i in [-3,-2,-1,1,2,3]:
        v=y+i*5.1
        line([(-50,v),(10,v)],.29,.222,'837f7c')
    for u in [-32,-3.2]:
        slab(box(u,y-10.8,u+1.6,y+10.8),.223,'97938f')
        slab(box(u+.13,y-9.6,u+1.47,y+9.6),.224,'dbd7cf')
    for r,z,col in [(10.2,.225,'666565'),(9.58,.227,'b6b3ac'),(9.13,.229,'e1dbd2')]:
        slab(Point(x,y).buffer(r,quad_segs=48),z,col)
    for i in range(144):
        a=i*tau/144
        slab(Point(x+9.37*cos(a),y+9.37*sin(a)).buffer(.093,quad_segs=2),.231,'565954')
    jets=[]
    for i in range(-4,5):
        for j in range(-4,5):
            X=x+2.02*i;Y=y+2.02*j
            if i*i+j*j>19:continue
            for r,col,z in [(.184,'a69d90',.232),(.131,'5c5b58',.233),(.065,'292e2d',.234)]:
                slab(Point(X,Y).buffer(r,quad_segs=3),z,col)
            jets.append([round(X,2),round(-Y,2),i,j])
    json.dump(jets,open('work/jets3.json','w'))
    for i in range(-4,5):
        d=i*2.02
        a=sqrt(9.1**2-d*d)
        for k in [0,1]:
            def pt(t):return (x+d,y+t) if k else (x+t,y+d)
            line([pt(-a),pt(a)],.022,.230,'b9b3ac')
    flush('音乐喷泉 · 齐平喷口与环形嵌边','03 · 场地')
def restaurant(g):
    place,R,bar,letters,P=_street_tools
    place(-43.57,88.1,-pi/2+.034)
    R(0,-.23,.14,17.4,.28,4.42,'252625')
    R(0,-.4,.24,17.15,.08,4.05,'344648')
    for k in range(25):R(-8.52+k*.71,-.478,.21,.056,.078,4.97,'171b1e')
    for k in range(7):R(0,-.474,.26+k*.68,17.19,.08,.06,'171b1e')
    for k in range(7):R(-8.47+k*2.82,-.52,.18,.17,.18,4.38,'202122')
    R(-5.47,-.65,2.55,5.86,.62,.18,'1a1818')
    R(2.79,-.7,3.68,7.3,.85,.13,'a51e18')
    letters('McDonald’s',.96,.77,-.85,4.09,'fffcf6')
    for x in [-6.22,-4.84]:
        def arch(i):return (x+.69*cos(i*pi/20),-.76,2.74+1.57*sin(i*pi/20))
        for i in range(20):bar(arch(i),arch(i+1),.15,'ffce13')
    for x in [-7,-1,6]:
        R(x,-2.3,.16,1.45,.78,.68,'a7764e')
        R(x,-2.3,.84,1.5,.81,.46,'416839')
    flush('麦当劳 · 西立面','01 · 建筑')
def southern(g):
    # A east, B south, C north, D west. Courtyard inferred from supplied plan + imagery.
    for key,q in south_parts:
        building(q,4,'南区教学楼 '+key+' 栋')
def stands():
    slab(B[77][1],.14,'b5c9ca',2.53)
    for k in range(10):
        x=136-k*1.04
        slab(box(x-1.04,-309,x,-203),2.67,'e6e1d4',.41*(k+1))
        for j in range(9):
            y=-308+j*11.6
            if j in [3,4,5]:continue
            for l in range(20):
                Y=y+l*.53
                slab(box(x-.8,Y,x-.38,Y+.49),2.68+.41*(k+1),'169db3' if j%2==0 else 'e6ecea',.2)
    slab(box(124,-274,133,-239),6.77,'efeee7',3.2)
    for j in range(3):
        slab(box(132.85,-271+11*j,133.14,-269+11*j),6.8,'344853',2.4)
    slab(box(121,-275,136,-238),10,'bfc3c2',.56)
    flush('体育部 · 分色看台与中央雨棚','02 · 体育')
def clocktower():
    place,R,bar,letters,P=_street_tools
    place(-58,-30,.036)
    R(0,0,.14,2.9,2.9,.35,'a8a499')
    R(0,0,.49,1.57,1.57,10.6,'668789')
    for i in [-1,1]:
        for j in [-1,1]:bar((i,j,.3),(i,j,11.9),.093,'c5ced2')
    for k in range(4):
        place(-58,-30,.036+k*pi/2)
        for j in range(42):R(0,-.85,.66+j*.231,1.85,.04,.039,'bbc5c2')
        for u,c,v in [(1.36,'254260',-1.1),(1.24,'f0f2e9',-1.13)]:
            face([P(a,v,9.3+d) for a,d in [(0,-u),(u,0),(0,u),(-u,0)]],c)
        for j in range(12):
            a=j*pi/6;R(.84*sin(a),-1.16,9.3+.84*cos(a),.087,.04,.087,'1c4663')
        bar((0,-1.2,9.3),(-.45,-1.2,9.57),.055,'194784')
        bar((0,-1.2,9.3),(.31,-1.2,9.99),.045,'194784')
    face([P(a,d,11.55+.22*a) for a,d in [(-1.2,-1.2),(1.2,-1.2),(1.2,1.2),(-1.2,1.2)]],'5c676b')
    flush('时光广场 · 钟塔','03 · 场地')
def sports_hall(g):
    place,R,bar,letters,P=_street_tools
    east=g.intersection(box(153,-155,250,-66))
    building(east,3,'球馆与游泳馆')
    slab(g.intersection(box(120,-140,154,-60)),.12,'dddcd5',15.75)
    def pt(t,r=29):return (149.75-r*cos(t),-102-r*sin(t))
    for j in range(30):
        a,d=[-.76+1.52*k/30 for k in [j,j+1]]
        def band(z,h,r,c):
            face([(*pt(a,r),z),(*pt(d,r),z),(*pt(d,r),z+h),(*pt(a,r),z+h)],c)
        band(.17,4.3,30.01,'42626a')
        band(4.47,11.8,30.2,'294955' if j%4 else '38565b')
        band(4.35,.31,30.36,'162e39')
        band(16.22,.39,30.36,'485860')
        for k in range(7):band(4.7+k*1.66,.062,30.29,'94aaaa')
        for k in range(2):band(.34+k*2.19,.078,30.10,'c9d3d6')
        slab(Point(pt(a,30.26)).buffer(.042,quad_segs=1),4.5,'7b939d',11.73)
        slab(Point(pt(a,30.07)).buffer(.056,quad_segs=1),.16,'bcc8c9',4.28)
        if j%4==1:slab(Point(pt(a,30.51)).buffer(.32,quad_segs=4),.16,'c0c7c7',4.23)
        for h in [4.46,16.59]:
            face([(*pt(a,30.35),h),(*pt(d,30.35),h),(*pt(d,25),h),(*pt(a,25),h)],'838d8d')
    slab(box(97,-116,122,-88),.139,'c4bfb4')
    for i,ch in enumerate('北邮体育馆'):
        a=(i-2)*.106
        place(*pt(a,30.22),-pi/2+a)
        R(0,0,16.6,3.22,.13,.085,'445359')
        for u in [-1,1]:R(u,0,16.6,.06,.08,1.64,'47545d')
        letters(ch,2.38,2.42,-.16,18.18,'ae2334')
    flush('北邮体育馆 · 西弧形玻璃门厅','01 · 建筑')
def hotel(g):
    place,R,bar,letters,P=_street_tools
    tower=g.intersection(box(-250,183,-215,219))
    building(tower,12,'北邮科技大厦 · 北塔')
    slab(g.intersection(box(-250,155,-215,183)),.14,'d1b38f',12)
    for x,y,ang in [(-231.6,158.25,.035),(-219.66,171,pi/2+.035)]:
        place(x,y,ang)
        for z in [4.06,11.45,12.08]:R(0,-.29,z,25,.71,.27,'aa8768')
        for k in [-1,0,1]:
            for z,h in [(.26,2.12),(4.6,3.96)]:
                u=7.48*k;r=2.24
                R(u,-.53,z,2*r,.09,h,'36556a')
                for i in range(14):
                    def q(j):return P(u+r*cos(j*pi/14),-.58,z+h+r*sin(j*pi/14))
                    face([P(u,-.58,z+h),q(i),q(i+1)],'385666')
                R(u,-.62,z,.069,.065,h+r,'b5a28a')
    flush('北邮科技大厦 · 拱窗裙楼','01 · 建筑')
def dorm(g,n,name,i):
    place,R,bar,letters,P=_street_tools
    building(g,n,name)
    sign=1 if i in [6,8] else -1
    x,y=g.centroid.coords[0]
    place(x,y,.032 if sign==-1 else pi+.032)
    d=10.16 if i in [5,6] else 8.3
    R(0,-d-2.36,.3,4.05,.29,n*3.5-.15,'478890')
    for u in [-2,-1,0,1,2]:R(u,-d-2.54,.35,.072,.08,n*3.5,'d7e1db')
    for j in range(1,n):
        z=j*3.5+.21
        R(0,-d-2.55,z,4.11,.07,.11,'bbcfcf')
        for side in [-1,1]:
            for u in [6.5,13.4,20.3]:
                R(side*u,-d,z,6.38,2.44,.22,'eeeadd')
                R(side*u,-d-1.16,z+.22,6.38,.13,.71,'e9e6d8')
                R(side*u,-d-1.19,z+1.03,6.4,.08,.06,'959a93')
    R(0,-d-2,3.31,8.4,5,.48,'ecebe2')
    for u in [-3.3,3.3]:R(u,-d-4,.14,.34,.34,3.19,'e6e1d4')
    R(0,-d-2.63,.14,3.88,.23,3.17,'284453')
    for u in [-1.8,-.9,0,.9,1.8]:R(u,-d-2.77,.14,.065,.06,3.17,'dfdad4')
    flush(name+' · 庭院侧','01 · 建筑')
clocktower()

# North row in the May 2026 album. Exact shop widths are approximate.
def retail_block():
    place,R,bar,letters,P=_street_tools
    parts=[B[i][1] for i in (2,74,88,89,90)]
    g=unary_union(parts).buffer(.035,join_style=2).buffer(-.035,join_style=2)
    print('Connected retail',g.geom_type,round(g.area))
    slab(g,.11,'a04234',4.4)
    slab(g.buffer(.1,join_style=2),4.51,'773129',.19)
    slab(g.buffer(-.28),4.71,'8a837e',.025)
    slab(g.buffer(.05),.12,'74342a',.24)
    flush('红楼 · 学苑风味餐厅及相连单层商业街','01 · 建筑')
    place(8.15,98.73,pi+.033)
    R(0,-1.44,.101,82,2.9,.143,'b38c80')
    R(0,-2.89,.11,82,.15,.151,'e6b035')
    R(0,-.79,3.04,82,1.58,.18,'d6d1c8')
    R(0,-.48,3.22,82,.46,1.37,'85352a')
    shops=[('数码文印社','b72f32'),('水果店','ede4d3'),('烘焙店','a46742'),('打印店','33526e'),('饮品简餐','ede6d4'),('瑞幸咖啡','284a8c'),('物美超市','30725a'),('眼镜店','f0e8dd'),('蜜雪冰城','bd3231'),('中国移动','206da6')]
    for j,(name,c) in enumerate(shops):
        u=-36.5+j*8.05
        R(u,-.79,3.24,7.99,.2,1.29,c)
        for k in range(5):
            R(u-2.6+k*1.3,-.45,.251,1.22,.09,2.66,'304553' if k%2 else '415b63')
            R(u-2.6+k*1.3,-.52,2.42,1.27,.09,.075,'171e24')
        R(u,-.57,.24,2.56,.11,.11,'ded6cf')
        for k in [-1,1]:R(u+k*.16,-.58,1.18,.042,.05,.58,'dbc38d')
        a,d,_=P(u,-.933,0)
        place(a,d,pi+.033);letters(name,.74,.8,0,3.89,'172e40' if c.startswith(('e','f')) else 'fff9ec')
        place(8.15,98.73,pi+.033)
    for u in [-24,0,24]:
        R(u,-2.35,.246,.1,.1,2.53,'293339')
        for k in [-1,1]:
            bar((u,-2.35,2.75),(u+k*.51,-2.35,3.04),.05,'27323a')
            R(u+k*.5,-2.35,3.02,.36,.32,.11,'e4e4cd')
    flush('物美与北侧沿街店铺','01 · 建筑')
    place(49.85,75.43,pi/2+.044)
    R(0,-1.42,.112,41,2.84,.133,'b48e80')
    R(0,-2.83,.12,41,.13,.14,'e6b035')
    for center in [-10.65,9.37]:
        R(center,-.24,.24,4.45,.22,2.87,'324855')
        for k in [-2,-1,0,1,2]:R(center+k*1.09,-.4,.25,.075,.08,2.91,'d3ccbd')
        R(center,-.75,3.06,5.4,1.5,.19,'e0dacc')
        R(center,-1.43,3.25,5.4,.13,.81,'79342a')
        x,y,_=P(center,-1.52,0);place(x,y,pi/2+.044)
        letters('学苑风味餐厅',.55,.69,0,3.65,'f6e1af')
        place(49.85,75.43,pi/2+.044)
    R(-.52,-.27,.85,12.15,.23,2.99,'365b34')
    rng=random.Random(42)
    for i in range(330):
        R(rng.uniform(-6.4,5.4),rng.uniform(-.47,-.38),rng.uniform(.88,3.5),.35,.1,.32,rng.choice(['44713b','416d39','3e5d2b','69814a','2d5128']))
    letters('BUPT',1.03,1.15,-.59,2.56,'f9eaca')
    flush('学苑风味餐厅 · 东侧入口与绿墙','01 · 建筑')
    place(38.8,53.47,.042)
    R(0,-.21,.26,4.3,.16,2.8,'334855')
    for k in range(-2,3):R(k,-.34,.26,.067,.1,2.75,'e2dad0')
    for v in [-8,-5,5,8]:
        R(v,-.21,1.08,2.25,.13,1.73,'476272')
        for k in range(-3,4):R(v+k*.29,-.32,1.08,.045,.06,1.74,'ccd0c8')
    R(0,-.85,3.12,5.8,1.64,.19,'efe8d5')
    flush('红楼 · 综合服务大厅南侧','01 · 建筑')
    obs.append(g.buffer(3.1))
    restaurant(B[2][1])
def tread(g,z,c,h):
    # Keep walking surfaces separate from roof and wall triangles.
    walksteps.append((g,z,c,h))
walksteps=[]
def flight(x,y,angle,width,count,depth,rise,start,landing=1.6,rail=False):
    place,R,bar,letters,P=_street_tools
    place(x,y,angle)
    for j in range(count):
        v=j*depth
        p=Polygon([P(u,w,0)[:2] for u,w in [(-width/2,v),(width/2,v),(width/2,v+depth),(-width/2,v+depth)]])
        tread(p,start,'c4bdb2' if j%2 else 'd3cec5',rise*(j+1))
        R(0,v+.029,start+rise*(j+1),width,.052,.007,'716d66')
    top=count*depth
    if landing>0:
        tread(Polygon([P(u,w,0)[:2] for u,w in [(-width/2,top),(width/2,top),(width/2,top+landing),(-width/2,top+landing)]]),start,'c6bfb5',rise*count)
    if rail:
        for side in [-1,1]:
            u=side*(width/2-.13)
            for j in [0,count//2,count]:
                z=start+rise*j
                bar((u,j*depth,z),(u,j*depth,z+1.02),.041,'858788')
            bar((u,0,start+1.02),(u,top,start+rise*count+1.02),.055,'6f7272')
    obs.append(LineString([P(0,0,0)[:2],P(0,top+landing,0)[:2]]).buffer(width/2))
def ground_stairs():
    flight(-151.5,111.6,-pi/2,3.4,8,.39,.13,.13,3.65,True)
    for side in [-1,1]:flight(119.5,-102+side*21,-pi/2,3.45,22,.38,.172,.14,1.19,True)
    flush('阶沿与楼梯扶手','03 · 场地')
    for g,z,c,h in walksteps:slab(g,z,c,h)
    flush('WalkSteps · 室外台阶与平台','03 · 场地')
    print('walk steps',len(walksteps))
def hall4(g):
    place,R,bar,letters,P=_street_tools
    slab(g,.14,'ece8df',12.7)
    slab(g.buffer(.19),.14,'838481',1.27)
    slab(g.buffer(.25),12.84,'f4eee5',.22)
    slab(g.buffer(-.45),13.07,'989892',.08)
    place(89,-147.33,pi+.021)
    R(0,-.32,1.38,27,.65,9.2,'752124')
    for j in range(7):
        x=-11.28+3.76*j
        R(x,-.68,1.4,3.32,.16,7.92,'28383b')
        for k in range(5):R(x,-.78,1.45+1.53*k,3.43,.06,.063,'14272d')
        R(x,-.81,1.46,.08,.06,7.86,'17272c')
        for u in [-1,1]:R(x+u*1.78,-.84,1.36,.19,.55,8.91,'782024')
    R(0,-1.44,4.34,18,2.23,.25,'343837')
    place(105.14,-146.7,pi+.021)
    for j,ch in enumerate('科学会堂'):letters(ch,1.18,1.28,-.19,9.1-j*1.55,'583831')
    for y in [-165.5,-204.99]:
        x=108 if y>-200 else 75
        place(x,y,pi/2 if y>-200 else .02)
        R(0,-.36,.14,3,.25,3.15,'36434a')
    flush('科学会堂 · 北厅','01 · 建筑')
    flight(89,-141.22,pi+.021,26,8,.39,.154,.15,2.28)
def plaza4():
    place,R,bar,letters,P=_street_tools
    flight(-46,-45,.025,16,2,.44,.146,.145,8.6)
    place(-46,-38,.025)
    R(0,0,.44,5.6,.7,.48,'e7e4de')
    letters('I    BUPT',.99,.56,-.24,1.36,'f6f5ef')
    def heart(k):
        t=tau*k/36
        return P(-1.04+.036*16*sin(t)**3,-.25,1.43+.036*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)))
    for j in range(36):face([P(-1.04,-.25,1.43),heart(j+1),heart(j)],'bb1428')
    for k in range(7):R(-7.5+2.5*k,-7.32,.14,.22,.25,.35,'494948')
    flush('时光广场 · 低台与立体字','03 · 场地')
def road4():
    place,R,bar,letters,P=_street_tools
    slab(Polygon([(-46,97.5),(49.1,100.5),(49.1,106),(-46,103)]),.128,'b08779')
    line([(-46,104.6),(55,108)],7,.131,'797b7a')
    line([(55,107),(62,-58)],5.5,.131,'797b7a')
    slab(box(73,-146,105,-136),.147,'c7bfb2')
    for j in range(9):line([(74+j*3.6,-141),(74+j*3.6,-136)],.095,.153,'756d64')
    for x,y,a in [(56.8,51.7,.03),(55.6,91,.035),(60,-62,.04),(-62,-130,.033)]:
        place(x,y,a)
        for j in range(-3,4):R(j*.66,0,.137,.36,2.5,.009,'eee9db')
    for (x,y),(u,v) in [((-42,104.75),(49,107.8)),((55,102),(56.5,58)),((58,45),(62,-57))]:
        L=hypot(u-x,v-y)
        place(x,y,atan2(v-y,u-x))
        for k in range(2,int(L)-3,6):R(k,0,.134,2.8,.094,.01,'e2c077')
        for j in [-1,1]:R(L*.5,j*2.43,.13,L,.11,.075,'dfab51')
    place(251,-51.1,pi/2+.036)
    R(0,0,.18,7.2,15,.015,'a55245')
    for u in [-3.3,3.3]:R(u,0,.196,.105,14.95,.015,'f2eee6')
    flush('街区标线与东门铺面','03 · 场地')
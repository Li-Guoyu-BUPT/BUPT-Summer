"""West-facing coordinates local to the east entrance. Reference vi.bupt.edu.cn/info/1102/1056.htm."""
def east_gate():
    place,R,bar,letters,P=_street_tools
    a=pi/2+.036
    x=253.45;y=-51.16
    place(x,y,a)
    stone='bbb8b0';light='d9dad8';metal='344858';red='be2038'
    R(0,-1,.068,30,13,.099,'aaa59b')
    R(0,1,.167,11,20,.012,'878a8a')
    R(-11,6,.17,10,7,1.03,'898e8d')
    R(-11,6,1.2,9.94,6.95,1.93,'507283')
    for sign in (-1,1):
        for i in range(11):R(i-16,6+sign*3.5,1.19,.063,.084,1.99,light)
        for i in range(8):R(-11+sign*5,2.5+i,1.19,.084,.063,1.99,light)
    for z in (1.27,1.79,3.04):R(-11,6,z,10.13,7.12,.063,light)
    R(-11,6,3.1,10.87,7.9,.59,stone)
    R(-11,6,3.69,11.01,8,.067,light)
    R(-11,6,3.757,10.38,7.54,.023,'858786')
    for u in (-1,1):
        for i in range(6):R(u*(5.55+i*.75),1.9,.20,.068,.077,3.48,metal)
        for z in (.23,2.66,3.65):R(u*7.45,1.9,z,3.98,.097,.093,metal)
        R(u*5.59,1.9,.185,.24,.24,3.71,metal)
        R(u*5.59,1.9,3.895,.28,.28,.065,light)
    R(9.5,0,.17,8,.92,2.82,stone)
    R(9.5,0,2.99,8.15,1,.084,light)
    R(9.5,0,.17,8.17,1.12,.47,'878784')
    R(9.5,-1,.17,8.1,1.09,.23,'878784')
    for i in range(27):R(5.755+i*.289,-1,.4,.293,.88,.48+.076*cos(i*2),'55794b' if i%3 else '668850')
    for j in range(2):
        place(x+9.5*cos(a),y+9.5*sin(a),a+j*pi)
        letters('北京邮电大学',1.2,1.14,-.492,2.10,red)
        letters('BEIJING UNIVERSITY OF POSTS AND TELECOMMUNICATIONS',.263,.145,-.492,1.20,red)
    flush('东门 · 校名石与门房','05 · 校园街景')
    if 'obs' in globals():obs.append(box(242,-68,256,-36))
east_gate()

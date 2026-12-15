"""The west entrance promenade. Local coordinates are in metres.
Reference photographs https://zsb.bupt.edu.cn/info/1044/1693.htm .
Morse pavement is a stylized numeric transcription of the motto."""
avenue_trees=[]
def avenue():
 import random
 from shapely.affinity import scale
 rng=random.Random(259)
 place,R,bar,letters,P=_street_tools
 def y(x):return -183.9+.043*(x+140)
 path=LineString([(-225,-190.8),(-210,y(-210)),(-54,y(-54))]).buffer(6.65)
 obs.append(path.buffer(7))
 slab(path,.181,'868284')
 slab(path.buffer(-.28),.191,'dcd8d2')
 for x in range(-208,-55):
  line([(x+.264,y(x)-6.34),(x-.264,y(x)+6.34)],.15 if x%9==0 else .019,.198,'b4b0ac')
 for i in range(-5,6):line([(-210,y(-210)+i),(-54,y(-54)+i)],.018,.202,'bab6b2')
 # Chinese telegraph codes (Unicode Unihan), transcribed as Morse numerals in four parallel lanes.
 for i,num in enumerate(['0624','1795','0590','1331','2417','2814','2867','5028']):
  for j,d in enumerate(num):
   n=int(d)
   seq='.'*n+'-'*(5-n) if n<=5 else '-'*(n-5)+'.'*(10-n)
   for k,m in enumerate(seq):
    x=-196+i*6.05+k*.9
    Y=y(x)+(1.5-j)*1.54
    place(x,Y,.043);R(0,0,.206,.50,1.54 if m=='-' else .39,.011,'495059')
 for x in range(-202,-75,7):
  if abs(x+140)<6 or abs(x+98)<7:continue
  for side in (-1,1):
   Y=y(x)+side*rng.uniform(8.4,9.8)
   avenue_trees.append((x,Y))
   place(x,Y,0)
   slab(Point(x,Y).buffer(.26,quad_segs=2),.09,'e0ddd1',1.42)
   h=rng.uniform(6,8.4)
   slab(Point(x,Y).buffer(.24,quad_segs=2),1.51,'765c47',h-1)
   for i in range(8):
    a=i*2.41
    z=h-2.8+i*.78;r=(3.4-i*.26)*rng.uniform(.72,1.15)
    dx,dy=cos(a)*r,sin(a)*r
    bar((0,0,z-1.8),(dx,dy,z+.15),.135,'72533e')
    def pt(j,s):return P(dx+r*.94*cos(j*tau/9)*s,dy+r*.84*sin(j*tau/9)*s,z+.31*sin(j*4.5))
    c=['2a5236','335c3b','486e42','587d40'][i//2]
    for j in range(9):
     face([pt(j,1),pt(j+1,1),P(dx,dy,z+1.37)],c)
     face([pt(j+1,1),pt(j,1),P(dx,dy,z-.55)],'2c5036')
 for x in (-192,-166,-121,-86):
  for side in (-1,1):
   place(x,y(x)+side*6.94,-pi/2+.043)
   R(0,0,.1,.19,.19,3.64,'5e6a72')
   for i in range(7):R(0,0,2.14+i*.215,.20,.20,.038,'bcc3c6')
   for j in (-1,1):
    for k in range(5):
     def wing(i,u):return P(j*(.12+.162*i),u*(.2+.03*i),3.51+.13*i-.013*i*i+.18*u*u)
     for u,v in ((-1,0),(0,1)):
      q=[wing(k,u),wing(k+1,u),wing(k+1,v),wing(k,v)]
      face(q,'f3f3dd');face(q[::-1],'ffffef')
    bar((0,0,3.44),(.59*j,0,3.88),.057,'838585')
 flush('摩斯电码路 · 油松与双翼灯','03 · 场地')
 # Asymmetric banded stone and carved traditional inscription.
 place(-140,-183.9,-pi/2+.043)
 R(0,0,.205,8.07,4.44,.057,'53535a');R(0,0,.262,7.58,3.94,.044,'a69680')
 silhouette=[(-2.88,.3),(-3.33,1.32),(-3.21,2.38),(-2.34,3.37),(-1.63,4.5),(-1.03,4.69),(.18,4.24),(.91,4.39),(1.86,4.04),(2.39,3.23),(3.23,2.04),(3.05,.29)]
 from shapely.geometry import Polygon
 from shapely.ops import triangulate
 poly=Polygon(silhouette)
 for j,(a,d) in enumerate(zip(silhouette,silhouette[1:]+silhouette[:1])):
  q=[P(a[0],-1.04,a[1]),P(d[0],-1.04,d[1]),P(d[0]*.84,.65,d[1]*.96),P(a[0]*.84,.65,a[1]*.96)]
  face(q,'9e8b74' if j%2 else 'bcad97')
  face([q[2],q[3],P(0,1.64,1.89)],'a79d8e')
 for tri in triangulate(poly):
  if poly.covers(tri.representative_point()):face([P(x,-1.04,z) for x,z in list(orient(tri).exterior.coords)[:-1]],'b8aa97')
 for j in range(77):
  z=.22+j*.065
  def band(i,k):
   x=i*.21
   return (x,z+.21*sin(x*3.3+z*.73)+.12*sin(x*.6+z*3)+.25*exp(-(x+1.6)**2)+k)
  c=rng.choice(['a29584','cbb9a3','928776','d9c9b6','b49979','aa9886'])
  w=rng.uniform(.008,.035)
  for i in range(-16,16):
   pts=[band(i,0),band(i+1,0),band(i+1,w),band(i,w)]
   if all(poly.contains(Point(a,d)) for a,d in pts):
    face([P(a,-1.046-j*.00011,d) for a,d in pts],c)
 for i in range(64):
  x=-3.42+i*.108
  R(x,-1.42,.31,.12,.54,rng.uniform(.21,.28),'527333')
  for k in range(2):R(x,-1.31-k*.22,rng.uniform(.54,.61),.104,.116,.094,rng.choice(['d32a41','f35562','efa0ae','a91c35']))
 for dx,word in ((.09,'敬業樂群'),(.94,'厚德博學')):
  place(-140+dx*.043,-183.9-dx,-pi/2+.043)
  for j,ch in enumerate(word):
   letters(ch,.615,.63,-1.068,3.29-j*.632,'9b281f')
   letters(ch,.615,.63,-1.081,3.31-j*.632,'d82821')
 flush('泰山校训石 · 厚德博學 敬業樂群','03 · 场地')
 obs.append(box(-52,-211,11,-143))
 fountain()

avenue()
def plaza_flag():
 place,R,bar,letters,P=_street_tools
 place(-44,-179,-pi/2)
 for i in range(3):R(0,0,.224+i*.152,4-i*.46,4-i*.46,.152,'d3cec3')
 bar((0,0,.68),(0,0,16),.109,'c2c1ba')
 R(0,0,15.99,.157,.157,.157,'daba62')
 def fabric(x,y,d=0):return P(.098+.148*x,.18*sin(x*.33)+d,15.8-.148*y-.21*(x/30)**2)
 for i in range(30):
  q=[fabric(i,20),fabric(i+1,20),fabric(i+1,0),fabric(i,0)]
  face(q,'d41122');face(q[::-1],'d41122')
 for x,y,r in [(5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)]:
  a=-pi/2 if r==3 else atan2(5-y,5-x)
  for d in [-.033,.033]:
   def star(i):
    t=a+i*pi/5;u=r*(.382 if i%2 else 1)
    return fabric(x+u*cos(t),y+u*sin(t),d)
   for k in range(10):
    q=[fabric(x,y,d),star(k),star(k+1)]
    face(q if d>0 else q[::-1],'ffe045')
 flush('广场旗台','03 · 场地')
plaza_flag()

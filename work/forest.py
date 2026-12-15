# Asymmetric, open-bottom bole and fork tubes end inside the crown or ground.
# Bole 30 triangles; 5 limbs 30; crown 5 x 20 plus 1 x 12 = 172.
_FOREST_RAMPS = (
 ('2f533a','446940','5e854a','7f9e51','a2b955'),
 ('364f2c','4b6931','628438','7e9d43','a7b958'),
 ('274e3d','376b4a','4e8351','719f60','8fb460'),
 ('485827','5d702d','788a38','929f40','b0ba56'),
 ('434e29','637135','819342','9ba945','c0be55'),
 ('50532e','777b39','9a9a44','b4ad45','cdb751'),
)
def tree(x,y):
 # Match previous scatter sequence so the same paths remain open.
 r=random.uniform(2,3.85)
 random.choice(range(9))
 for _ in range(3):random.random()
 rng=random.Random((round(100*x)*7919)^(round(100*y)*359))
 U=rng.uniform
 pal=rng.choices(_FOREST_RAMPS,[28,23,20,14,11,4])[0]
 a=U(0,tau);R=r*U(.91,1.04)
 tall=rng.random()<.18
 width=R*(.76 if tall else 1.0)
 stretch=1.42 if tall else U(.87,1.15)
 fork=U(1.85,2.45)+.15*r
 X=x+R*U(-.1,.1);Y=y+R*U(-.1,.1)
 radius=R*U(.064,.09)
 bark=rng.choice(('665040','635141','6e5945','655549'))
 def ring(X,Y,z,r,n,angle):
  return [(X+r*cos(angle+tau*i/n),Y+r*sin(angle+tau*i/n),z) for i in range(n)]
 def tube(p,q,col):
  for i in range(len(p)):face([p[i-1],p[i],q[i],q[i-1]],col)
 base=ring(x,y,.02,radius*1.68,5,a)
 ankle=ring(x,y,.48,radius*1.1,5,a)
 lime=ring(x+(X-x)*.45,y+(Y-y)*.45,U(1.21,1.48),radius,5,a)
 joint=ring(X,Y,fork+.26,radius*.83,5,a)
 tube(base,ankle,'d2cfc0');tube(ankle,lime,'e3e0d0');tube(lime,joint,bark)
 def leaf(C,D,H,s,ang,lit,n=5):
  # Staggered irregular pentagons, bottom in cool shade, sunlit tips.
  sx,sy=s*U(.85,1.17),s*U(.86,1.12)
  sz=s*stretch*U(.91,1.18)
  def vertex(i,k,z):
   theta=ang+(i+k*.5)*tau/n+U(-.14,.14)
   f=U(.83,1.12)
   return C+sx*cos(theta)*f,D+sy*sin(theta)*f,H+sz*(z+U(-.14,.14))
  bottom=(C+sx*U(-.26,.26),D+sy*U(-.26,.26),H-sz*U(.95,1.22))
  top=(C+sx*U(-.35,.35),D+sy*U(-.35,.35),H+sz*U(.98,1.24))
  L=[vertex(i,0,-.37) for i in range(n)]
  T=[vertex(i,1,.39) for i in range(n)]
  def tone(k):return pal[max(0,min(4,k+lit+rng.choice((0,0,0,-1,1))))]
  for i in range(n):
   face([bottom,L[i],L[i-1]],tone(0))
   face([L[i-1],L[i],T[i-1]],tone(1))
   face([L[i],T[i],T[i-1]],tone(2))
   face([T[i-1],T[i],top],tone(3))
 for j in range(5):
  t=a+j*2.39996+U(-.13,.13)
  side=width*U(.55,.78) if j<4 else width*.13
  C=X+side*cos(t);D=Y+side*sin(t)
  H=fork+R*stretch*((.76+j*.14+U(-.21,.21)) if j<4 else 1.65)
  s=width*(U(.58,.85) if j<4 else .87)
  tube(ring(X,Y,fork+.045*j,radius*.61,3,t),ring(C,D,H,radius*.24,3,t),bark)
  leaf(C,D,H,s,t,1 if j==4 else 0)
  if j==2:leaf(C+.57*s*cos(t),D+.57*s*sin(t),H+.55*s,s*.58,t+.5,1,3)

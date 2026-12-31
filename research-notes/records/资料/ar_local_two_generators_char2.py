from functools import lru_cache
# Scalars in F2[d], represented by bit masks
def scalar(x,y):
 v=0
 while x:
  if x&1:v^=y
  x>>=1;y<<=1
 return v
basis=['','x','y','xx','xy','xxx','xxy','xxxy']
@lru_cache(None)
def reduce(w):
 if len(w)>4 or 'xxxx' in w:return ()
 if w in basis:return ((w,1),)
 f={}
 if 'yy' in w:r=[('yy','xxx',1)]
 else:r=[('yx','xy',1),('yx','xxx',1),('yx','xxy',2)]
 for a,b,c in r:
  for v,k in reduce(w.replace(a,b,1)):f[v]=f.get(v,0)^scalar(c,k)
 return tuple(f.items())
class V:
 def __init__(self,v={}):self.v={a:c for a,c in v.items() if c}
 def __add__(self,b):return V({a:self.v.get(a,0)^b.v.get(a,0) for a in set(self.v)|set(b.v)})
 def __mul__(self,b):
  u=V()
  for (m,t),c in self.v.items():
   for (n,r),e in b.v.items():
    for l,i,s in ([(n,r,1)] if t==0 else [(j,i+r,k) for (j,i),k in T[n].v.items() if i+r<2]):
     u=u+V({(j,i):scalar(scalar(c,e),scalar(s,k)) for j,k in reduce(m+l)})
  return u
 def __pow__(self,n):
  u=one
  for i in range(n):u=u*self
  return u
 def __eq__(self,w):return self.v==w.v
 def __repr__(self):return repr(self.v)
def elem(w,t=0):return V({(w,t):1})
zero=V()
one,x,y,L,Q,x3,E,z=(elem(w) for w in basis)
d=V({('',0):2});t=elem('',1)
dl=d*L+d**4*E
s=x+d*y;K=L*s
f={ 'x':x+d*dl,'y':y+dl }
D={'x':L,'y':zero}
T={'':t}
for a in basis[1:]:T[a]=f[a[0]]*T[a[1:]]+D[a[0]]*elem(a[1:])
H=[elem(w,i) for i in range(2) for w in basis]
for a in H:
 for b in H:
  for c in H:assert (a*b)*c==a*(b*c),(a,b,c)
X=x+d*s*t;Y=y+s*t
assert X*Y==Y*X and X+d*Y==s
assert Y**2==x3+(d*K+d**4*z)*t
assert X**2==L+d*K+(d**3*K+d**6*z)*t
assert X**3==x3+d**2*z+(d*K+d**4*z)*t
assert Y**2==X**3+d**2*z and X**3*Y==z and X**4==zero
B=X**2*s
assert B==K,(B,K)
assert X**2*Y==E+d*z+(K+d**3*z)*t
def modz(a):return V({(m,r):v for (m,r),v in a.v.items() if m!='xxxy'})
gs=s+d**3*K
gy=Y+(d+one)*(X**2+d*K)+d**4*X**2*Y
assert t*s+(gs+d**6*z)*t+X**2+d*K==zero
assert t*Y+(gy+d**5*z)*t==zero
assert modz(gy+gs*t+y+(d+one)*L+d**4*E)==zero
print("F2[d]: 4096 triples, commuting generators, both socle identities and induced twist passed.")

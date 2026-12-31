from fractions import Fraction as F
from itertools import product
def ranknull(m,mod=0):
 a=[[F(v) for v in row] for row in m];n=len(a); piv=[]
 for j in range(n):
  sel=next((i for i in range(len(piv),n) if a[i][j]),-1)
  if sel==-1:continue
  i=len(piv);piv.append(j);a[i],a[sel]=a[sel],a[i];r=a[i]
  a[i]=r=[v/r[j] for v in r]
  for k in range(n):
   if k!=i:
    x=a[k][j];a[k]=[(v-x*w)%mod if mod else v-x*w for v,w in zip(a[k],r)]
 free=[j for j in range(n) if j not in piv]
 return len(piv),[[(-a[piv.index(k)][j] if k in piv else int(k==j)) for j in free] for k in range(n)]
def test(types):
 r=4;A,B,C=[[str(z)+str(i) for i in range(r)]*2 for z in 'ABC']
 orig=[(u,v) for i in range(r) for u,v in [(A[i],B[i]),(A[i],B[i+1]),(B[i],C[i]),(B[i+1],C[i]),(C[i],A[i]),(C[i],A[i+1])]]
 def rot(v):
  return {'B':'C','C':'A','A':'B'}[v[0]]+str((int(v[1])-(v[0]=='B'))%r)
 def pow(v,j):
  for _ in range(j): v=rot(v)
  return v
 for (h,l),e in zip([(0,0),(1,3),(2,2)],types):
  u,a,b,d,x=[pow(v,h) for v in [C[l],B[l+1],A[l+1],B[l],A[l]]]
  i='i'+str(h);j='j'+str(h);t='t'+str(h)
  assert all(o in orig for o in [(a,u),(u,b),(d,u),(u,x)])
  orig=[(k,y) for k,y in orig if k!=u and y!=u]+[(a,i),(i,b),(d,j),(j,x)]+([(i,t),(t,j)] if e else [(i,j)])
 verts=sorted(set(v for p in orig for v in p))
 M=[[int((u,v) in orig)-int((v,u) in orig) for v in verts]for u in verts]
 q,V=ranknull(M);p,W=ranknull(M,2)
 print(types,len(M),q,p,"zeros",[v for v,h in zip(verts,V) if not any(h)])
 if len(M)>=16 and p>=14:print(' '.join(k+":"+','.join(map(str,v)) for k,v in zip(verts,V)))
for x in product(range(2),repeat=3):test(x)

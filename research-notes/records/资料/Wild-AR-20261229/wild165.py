"""Exploratory test, see note 165.  Run with Python and python-sat."""
from pathlib import Path
import sys
base = Path(__file__).resolve().parent
sys.path.insert(0, str(base.parent/'outputs'/'wild136_sat'))
from wild137 import *
from pysat.solvers import Solver
from pysat.card import CardEnc
from itertools import permutations
P=[x+241 for x in D]
def more():
 for x in D:
  yield [-P[x],-P[mv(x,6)]]
  for Z in (H,R,L): yield [-Z[x],P[x]]
  for y in out[x]:
   for f in fibers(x,y):yield [-P[x],-P[mv(y,-6)]]+[P[z] for z in f]
   for a in fibers(x,y):
    for z in a:
     if x!=z and mv(y,-6)!=z:
      yield [-H[x],-H[mv(y,-6)],-H[z]]
def transforms():
 for p in permutations(leaves):
  for i in range(0,40,2):
   for sign in [-1,1]:
    yield [pos(sign*ht(x)+i,((0,)+p)[x%4]) for x in D]
tt=list(transforms())
def gen(n,mode='equals',level=5,cap=100000,verb=False):
 cc=list(clauses(level))+list(more())+[[H[0],H[1]]]
 cc+=getattr(CardEnc,mode)(lits=H,bound=n,top_id=320).clauses
 with Solver(name='cadical195',bootstrap_with=cc) as s:
  k=0
  while s.solve():
   h,r,l=decode(s.get_model());k+=1
   yield h,r,l
   if verb and k%1000==0:print(n,k,s.accum_stats(),flush=True)
   if k>=cap: raise RuntimeError("cap reached")
   for t in tt:
    z=[t[x] for x in h]
    if 0 not in z and 1 not in z:continue
    s.add_clause([-H[x] for x in z])
  print(n,k,s.accum_stats(),flush=True)
def vec(h,i):
 j=h%6
 t=(1,1,2,1,1,0)[j]
 return tuple((-1)**(h//6%2)*x for x in (t,*(int((j in [2,4]) or (j in [1,5] and i==z) or (j==3 and i!=z)) for z in leaves)))
def chi(x,y):
 return sum(a*b for a,b in zip(x,y))-sum(x[1:])*y[0]
def nil(hset):
 def reduce(x):
  for h in hset:
   v=vec(ht(h),h%4)
   c=chi(v,x); x=tuple(a-c*b for a,b in zip(x,v))
  # sigma inverse = A^-T A? sigma y=A^-1 A^t y, inverse =A^-t A, yes
  y=x[0]
  return (sum(x)-3*y, *(a-y for a in x[1:]))
 for i in range(4):
  x=tuple(int(i==j) for j in range(4))
  for r in range(4):x=reduce(x)
  if any(x):return False
 return True
import json

from collections import deque
def closure(h):
 q=deque(h)
 seen=set(h)
 while q:
  x=q.popleft()
  for y in out[x]:
   if mv(y,-6) in seen:
    for f in fibers(x,y):
     for z in f:
      if z not in seen:seen.add(z);q.append(z)
  y=mv(x,6)
  for a in inc[y]:
   if a in seen:
    for f in fibers(a,y):
     for z in f:
      if z not in seen:seen.add(z);q.append(z)
 return seen
def chk(h,r,l):
 for x in h:
  f=closure([z for z in h if z!=x])
  if x in f:return 1
  for a in inc[x]:
   if a in r and any(z in f and hom(z,x) for z in out[a]):return 2
  for a in out[x]:
   if a in l and any(z in f and hom(x,z) for z in inc[a]):return 2
 return 0
from collections import Counter

def canonical(h):
 return min(tuple(sorted(t[x] for x in h)) for t in tt)
if __name__ == '__main__':
 prev=json.loads((base/'wild165_candidates.json').read_text())
 for n in range(9,16):
  a=list(gen(n));b=[(h,r,l) for h,r,l in a if nil(h)]
  print(n,len(a),len(b),Counter(chk(*row) for row in a),flush=True)
  print("old sets lost",len({canonical(h) for h,r,l in prev.get(str(n),[])} - {canonical(h) for h,r,l in a}),flush=True)

import sys
sys.path.insert(0,"outputs")
from check_radicals import Surface
from check_covers import numbers
from independent import certified_smith
from collections import Counter
for word in ("AA","BB"):
 A=Surface(word,1)
 *_,C,Q=numbers(word,1)
 n=A.n
 rows=[]
 for g in A.q1:
    if A.L[g]==1:continue
    j=A.s[g];i=A.s[A.finv[g]]
    rows.append(C[j]+[int(k==i)+int(k==j) for k in range(n)])
 def chk(R):
    M=[[R[i][j] if i<len(R) and j<len(R[0]) else 0 for j in range(max(len(R),len(R[0])))] for i in range(max(len(R),len(R[0])))]
    return len(M)-Counter(certified_smith(M))[0]
 print(word,len(rows),chk(rows),chk([r[n:] for r in rows]))
 for i in range(n):
    rows.append([2*C[i][j]-sum(C[i][k]*C[k][j] for k in range(n)) for j in range(n)]+[int(i==j)+Q[j][i]-sum(Q[j][k]*C[k][i] for k in range(n)) for j in range(n)])
 print(word,len(rows),chk(rows),chk([r[n:] for r in rows]))


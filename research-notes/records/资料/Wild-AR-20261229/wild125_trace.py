from wild125 import *
J=M(17,17) # internal maps with zero top and socle, rows Y_X, columns Ypre of Y
# A->B
for r,ker in [('a0',[1]*3),('a*',[1]*3)]+[(a(i),[int(i==j) for j in I]) for i in I]:
 t=S[0,Y.index(r)]
 for i in I:J[Y.index(r),Y.index(d(i))]=t-ker[i-1]
 J[Y.index(r),Y.index('b*')]=2*t-sum(ker)+(r=='a0')
# B->C
for r in ['b*']+[b(i) for i in I]+[d(i) for i in I]:
 for p in ['c0']+[c(i) for i in I]:
  ids=[j for j in I if p!=c(j)]
  J[Y.index(r),Y.index(p)]=sum(S[j,Y.index(r)] for j in ids)-int(r=='b*' or r in [d(i) for i in ids])
# C->A
for p in ['a0','a*']+[a(i) for i in I]:
 J[Y.index('cp'),Y.index(p)]= 2 if p=='a0' else (3 if p=='a*' else 1)
 for j in I:J[Y.index(c(j)),Y.index(p)]=int(p in ('a0','a*',a(j)))
Vloc=np.hstack([L,R-L@T])
Q=np.block([[M(5,5),S+L.T@J],[M(17,5),(R-L@T).T@J]])
X,O=pair(np.eye(5,dtype=int)*3)

R0=R-L@T
assert np.array_equal(S@L,np.eye(5,dtype=int))
assert not (S@R0).any()
assert np.array_equal(G@L,S.T)
assert not (L.T@J).any()
assert np.array_equal(G@R0,J.T@R0-R0.T@J)
assert np.array_equal(L.T@G@R0,(T@L).T@S-T)
assert np.array_equal(R0.T@G@R0-(T@R0-S).T@S,G)
assert not (X@O+Q-Q.T).any()
assert np.array_equal(O.T@X@O,X)
print('Seven local integer identities and two global test identities hold.')

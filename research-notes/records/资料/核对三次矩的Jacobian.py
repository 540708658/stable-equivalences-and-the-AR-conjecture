# Integer certificate for the Jacobian in the small embedding dimensions.
# All computations are modulo 101. Each output line gives r, det(I+S),
# the row sums of O, the number of distinct points and the first maximal minor.
import itertools as it
P=101
def det(B):
    R=[[(a%P)for a in l]for l in B]
    t=1
    for i in range(len(R)):
        j=next((u for u in range(i,len(R)) if R[u][i]),None)
        if j is None:return 0
        if j!=i:
            R[i],R[j]=R[j],R[i]
            t=-t
        t=R[i][i]*t%P
        for j in range(i+1,len(R)):
            f=R[j][i]*pow(R[i][i],P-2,P)%P
            R[j]=[(x-y*f)%P for x,y in zip(R[j],R[i])]
    return t
def verify(r):
    n=r+1
    I=range(n)
    def f(i,j):return (i+1)*(j+1)+i+3*j
    S=[[0 if i==j else f(i,j) if i<j else -f(j,i)for j in I]for i in I]
    U=[[int(i==j)+S[i][j]for j in I]for i in I]
    v=det(U)
    O=[[det([[2*int(h==j) if l==i else U[h][l]for l in I]for h in I])*pow(v,P-2,P)-int(i==j)for j in I]for i in I]
    pts=[[int(i==j)for j in I]for i in I]+O
    weights=[sum(b)%P for b in pts]
    def D(row,vel,t):
        a=sum(row)%P
        z=pow(a,-1,P)
        i,j,k=t
        return z*(vel[i]*row[j]*row[k]+row[i]*vel[j]*row[k]+row[i]*row[j]*vel[k])-z*z*sum(vel)*row[i]*row[j]*row[k]
    def col(vel):
        return [sum((1 if l<n else -1)*D(b,d,t)for l,(b,d)in enumerate(zip(pts,vel)))%P for t in it.combinations_with_replacement(range(1,n),3)]
    def linear(i,j):
        return col([[b[j]*(int(k==i)-int(not k))for k in I]for b in pts])
    C=[linear(i,j)for i,j in it.product(range(1,n),repeat=2)]
    C+=[col([ [int(l==i+n)*O[j][k]-int(l==j+n)*O[i][k] for k in I]for l in range(2*n)])for i,j in it.combinations(I,2)]
    print(r,v,weights[n:],len(set(tuple(x*pow(a,-1,P)%P for x in row[1:])for row,a in zip(pts,weights))),det(C[:len(C[0])]))
for r in range(1,6):verify(r)

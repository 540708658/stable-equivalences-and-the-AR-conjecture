from fractions import Fraction
def rank(M):
    M=[list(map(Fraction,row)) for row in M]
    r=0
    for j in range(len(M[0]) if M else 0):
        k=next((i for i in range(r,len(M)) if M[i][j]),None)
        if k is None: continue
        M[r],M[k]=M[k],M[r]
        for i in range(r+1,len(M)):
            u=M[i][j]/M[r][j]
            if u: M[i]=[a-u*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
def compute(n,r):
    positions=lambda j: [(j-r+x)%n for x in range(2*r+1)]
    T=[positions(j)[0::2] for j in range(n)]
    S=[positions(j)[1::2] for j in range(n)]
    t=[v.count(0) for v in T]; s=[v.count(0) for v in S]
    def H(i,j):
        C=[(k,l,a) for k,a in enumerate(S[i]) for l,b in enumerate(T[j]) if a==b]
        D=[(x,y,a) for x,a in enumerate(T[i]) for y,b in enumerate(S[j]) if a==b]
        M=[[int((x,y) in ((k,l-1),(k+1,l))) for k,l,_ in C] for x,y,_ in D]
        assert rank(M)==len(C)==len(D)
        O=[[z for z,c in zip(row,C) if c[2]] for row,d in zip(M,D) if d[2]]
        # p_e with support 0 removed
        return rank(O)-len(D)+s[i]*t[j]+t[i]*s[j]
    return t,s,[[H(i,j) for j in range(n)] for i in range(n)]
if __name__=="__main__":
    for n in [3,4,5]:
        for r in range(1,12):
            t,s,H=compute(n,r)
            print(n,r,t,s,H)

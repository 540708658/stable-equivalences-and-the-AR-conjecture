"""Small integer matrices from Section 2 of 16-shift-cuts.md."""
from check_radicals import Surface
from check_covers import numbers
from independent import certified_smith
from collections import Counter


def rank(rows):
    size=max(len(rows),len(rows[0]))
    padded=[[rows[i][j] if i<len(rows) and j<len(rows[0]) else 0
             for j in range(size)] for i in range(size)]
    return size-Counter(certified_smith(padded))[0]


def run(word):
    A=Surface(word,1)
    *_,C,Q=numbers(word,1)
    n=A.n
    r=rank(C)
    pairs=[]
    differences=[]
    for g in A.q1:
        if A.L[g]==1:continue
        j=A.s[g]
        f=A.s[A.finv[g]]
        u=A.s[A.ginv[g]]
        pairs.append(C[j]+[int(k==f)+int(k==j) for k in range(n)])
        col=[sum(Q[j][l]*C[l][k] for l in range(n))-C[j][k] for k in range(n)]
        differences.append(col+[int(k==j)-int(k==u) for k in range(n)])
    initial=rank(pairs)
    for i in range(n):
        pairs.append([2*C[i][j]-sum(C[i][k]*C[k][j] for k in range(n))
                      for j in range(n)]+[int(i==j)+Q[j][i]-
                      sum(Q[j][k]*C[k][i] for k in range(n)) for j in range(n)])
    a,b=rank(differences),rank([c[n:] for c in differences])
    assert rank(pairs)==n+r and a-b==r
    print(word,"r",r,"short only",initial,"with W",rank(pairs),
          "H rank",n,"cuts",a,b,"kernel image",a-b)


if __name__=="__main__":
    run("AA")
    run("BB")


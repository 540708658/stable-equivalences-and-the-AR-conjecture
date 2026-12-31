import math,itertools
from functools import cache
def parts(n,low=2):
    if n==1:
        yield ()
        return
    if n<low:return
    yield (n,)
    for i in range(low,math.isqrt(n)+1):
        if n%i==0 and math.gcd(i,n//i)==1:
            for p in parts(n//i,i+1):yield (i,)+p

def compute(N,lb,ub,forceChar3=False):
    stats={}
    for D in range(1,N+1):
        for b in (0,1):
            if b and not D%3:continue
            ps=list(parts(D))
            for a0 in ps:
                if len(a0)>2-b:continue
                wa=sum(D-D//w for w in a0)
                for P in range(lb,ub+1):
                    hs=3*D*(P-4)+4*b*D+3*wa
                    H=hs//(3 if not b else 1)
                    if H%2==0:continue
                    for a in ps:
                        h=len(a)
                        w=sum(D-D//u for u in a)
                        diff=3*(w-wa)-D*b
                        g=math.gcd(H,D)
                        assert g==1
                        u=-pow(D,-1,H)*diff%H
                        if u==b or u>P+b-max(1,h):continue
                        if u and H%3==0:continue
                        if u and forceChar3 and not b and D%3:continue
                        p=P+b-u
                        if D%2==1 and (P-p)%4:continue
                        if D%2==0 and (P-p)%2:continue # check necessity
                        ratio=(hs+diff+u*D)//H
                        sig=(b,ratio,u-b,len(a0),h)
                        stats.setdefault(sig,[])
                        if len(stats[sig])<2:stats[sig].append((a0,a,P,p,u,H))
    return stats
if __name__=='__main__':
    R=compute(12000,8,35)
    print(len(R));print(*list(R.items())[:70],sep='\n')


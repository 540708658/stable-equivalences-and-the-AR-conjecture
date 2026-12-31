"""Check the formulae for the characteristic-two cases in note 113.
Use the path basis, q = Nakayama shift, a,b = lengths of the two full powers.
"""
def rank_mod_two(rows):
    pivots = {}
    for r in rows:
        while r:
            j = r.bit_length()-1
            if j not in pivots:
                pivots[j]=r
                break
            r ^= pivots[j]
    return len(pivots)

def check(m,a,b,case):
    n = m if case == 1 else 2*m
    u,v = pow(a,-1,n),pow(b,-1,n)
    d = int(case==1)
    assert (u+v-1-(0 if d else m))%n==0
    J = list(range(1,a)) + list(range(-1,-b,-1)) + [a]
    def step(p):
        return (p*u if p>=0 else -p*v)%n
    def mul(p,t):
        if not p or not t:
            return p+t
        if p==a or t==a:
            return None
        if p*t<0:
            return a if (p,t)==(-1,1) and d else None
        if 0 < p+t <= a or -b < p+t < 0:
            return p+t
        if p+t==-b:
            return a
        return None
    def twist(t):
        if not d:
            return {t}
        if t==1:
            return {1,1-b}
        if t==-1:
            return {-1,a-1} ^ ({1-b} if a==2 else set())
        return {t}
    lifts = {1:{1}, -1:{-1}}
    counts = []
    for l in range(4*m):
        basis = {(i,p):0 for i in range(n) for p in J if (step(p)-l)%n==0}
        for j,k in enumerate(basis):
            basis[k] = 1<<j
        rows = []
        for r in (1,-1):
            for t in [0]+J:
                if (step(r)+step(t)-l)%n:
                    continue
                for i in range(n):
                    s=mul(r,t)
                    row = 0 if s is None else basis[i,s]
                    for y in lifts[r]:
                        s=mul(t,y)
                        if s is not None:
                            row ^= basis[(i+step(r))%n,s]
                    rows.append(row)
        actual = len(basis)-rank_mod_two(rows)
        counts.append(actual)
        for r, terms in lifts.items():
            p=set()
            for s in terms:
                p ^= twist(s)
            lifts[r] = p
        expected = sum((step(s)-l)%n==0 for s in J if s!=a)
        if case==2:
            expected += (l-1)%n==0
        elif a>2:
            expected += (l%2)*(((l-1)%n==0)-((l-u)%n==0)-((l-v)%n==0))
        else:
            expected += int(l%4==1 and (l-1)%n==0) - (2*(l%2)+int(l%4==2))*((l-u)%n==0)
        assert actual==expected,(m,a,b,case,l,actual,expected)
    return counts

if __name__=="__main__":
    from math import gcd
    for case in [1,2]:
        examples = 0
        for m in [1,3,5,7,9]:
            n = m if case==1 else 2*m
            for a in range(2,14):
                for b in range(max(3,a),20):
                    if gcd(n,a*b)>1 or (pow(a,-1,n)+pow(b,-1,n)-1-(0 if case==1 else m))%n:
                        continue
                    check(m,a,b,case)
                    examples += 1
        print("case", case, examples, "pairs passed")

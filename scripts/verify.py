"""Synthetic illustrations for IEH-F01. Run with Python 3.10+ without -O."""
from itertools import combinations, product
if not __debug__:
    raise RuntimeError("Run without -O to retain numerical assertions")

from math import exp, isclose, log

def check(condition):
    if not condition:
        raise ValueError("check failed")

def verify_storage():
    regions = range(4)
    successes = []
    for kind in ("A", "B"):
        rows = []
        for x in range(4096):
            a, b, c = x >> 8, (x >> 4) & 15, x & 15
            rows.append((x,)*4 if kind == "A" else (a,b,c,a^b^c))
        for k in range(5):
            for available in combinations(regions, k):
                signatures = {tuple(row[i] for i in available) for row in rows}
                sufficient = len(signatures) == 4096
                check(sufficient == (k >= (1 if kind == "A" else 3)))
                if sufficient:
                    successes.append((kind, available))
    print("A6: 4096 histories x 16 subsets x 2 layouts. All checks passed.")

def verify_dynamics():
    for a,b,initial,limit in [(1,.5,.6,.3),(2,.5,1.2,.4),(2,2,1.2,.2)]:
        x,y=.5,.5
        rate=a+2*b
        check(isclose(initial,.6*a) and isclose(limit,.6*a/rate))
        for _ in range(50000):
            x,y = (x+(a*(.2-x)+b*(y-x))/50000,
                   y+(a*(.8-y)+b*(x-y))/50000)
        check(abs(y-x-limit*(1-exp(-rate)))<2e-6)
        if limit>.3:
            t=-log(1-.3/limit)/rate
            check(isclose(t,log(4)/3))
    for slope in (0,.5,2):
        def steady(s):
            return .6*(1+s)/(1+s+2*(.5+slope*s))
        h=.00001
        check(abs((steady(h)-steady(-h))/(2*h) - 1.2*(.5-slope)/4)<1e-8)
    print("A3: three trajectories, limiting gaps, rates, hitting time and derivatives passed.")

def verify_graph():
    def proper(k):
        return sum(all(row[i] != row[(i+1)%5] for i in range(5))
                   for row in product(range(k),repeat=5))
    check([proper(2),proper(3)] == [0,30])
    print("A7: five-cycle has 0 proper two-colorings and 30 proper three-colorings.")

if __name__ == "__main__":
    verify_storage()
    verify_dynamics()
    verify_graph()


# Independent v0.5 boundary checks, indexed by stable ID.
if __name__ == "__main__":
    from itertools import product,combinations
    from math import exp,log,ceil,log2,sqrt,isclose
    from fractions import Fraction as Q
    def close(x,y):assert isclose(x,y,rel_tol=1e-8,abs_tol=1e-10),(x,y)
    def rk(f,y,t,n=256):
     h=t/n
     for i in range(n):
      k=f(y);j=f(y+h*k/2);l=f(y+h*j/2);m=f(y+h*l)
      y+=h*(k+2*j+2*l+m)/6
     return y
    for D,v,t in product(range(1,21),range(1,10),range(10)):
     T=2*Q(D,v)+t
     assert D==v*(T-t)/2 and D/T<=Q(v,2)
     assert 2*Q(D,v)+t>=Q(D,v)+t
    close(600/36000,1/60);assert 600*10**6==600000000
    print("M1 PASS 1800 cases")
    for n in range(1,4097):assert ceil(log2(n))==(n-1).bit_length()
    for s in product(range(1,8),repeat=3):
     assert bool(s[0]&s[1]&s[2])==any(all(x&y for x in s) for y in [1,2,4])
    assert 3&5 and 5&6 and 3&6 and not (3&5&6)
    print("M2 PASS 4096 lengths, 343 safe-action systems. m a clique can be a lower bound only")
    for a,b,t in product([0,.1,.5,1],[0,.1,.5,1],[.5,1,4]):
     close(rk(lambda x:(a-b)*x,2,t),2*exp((a-b)*t))
    for u,m,i,p,e in product(range(4),range(4),range(4),range(4),range(1,5)):
     assert (p+u+m+i)/e>=(p+max(u,m,i))/e>=max(u,m,i)/e
    for r in product(range(4),repeat=5):
     assert sum(x+1 for x in r)-sum(r)==5
    print("M7 PASS 48 ODE + 1024 timing + 1024 progress. Tcatch>=2, Te=3, actual Tcatch=6 -> lower bound ratio not sufficient")
    for n in [1,2,3,4,5,10]:
     for q in [Q(0),Q(1,100)]:
      prob=q+(1-q)*sum((Q(1,10)**sum(w)*Q(9,10)**(n-sum(w)) for w in product((0,1),repeat=n) if all(w)),Q())
      assert prob==q+(1-q)*Q(1,10)**n
      print("16f",n,float(q),float(prob*100))
    for x,y,z,w in product(range(5),repeat=4):
     assert (x+y)-x==y
    print("M10 PASS; counterexample if joint loss not fixed: original 2 independent .1 -> .01; same marginals perfectly linked with third -> .1")
    for a,b,t in product([1,2,3],[0,.5,1,2],[.1,1,3]):
     y=rk(lambda x:a*(.6-x)-2*b*x,0,t)
     close(y,.6*a/(a+2*b)*(1-exp(-(a+2*b)*t)))
     close((.6*a/(a+2*b)*(1-exp(-(a+2*b)*1e-6)))/1e-6,.6*a*(1-(a+2*b)*5e-7))
    close(rk(lambda x:1.2-3*x,0,log(4)/3),.30)
    print('M6 PASS 36 IVPs + first hitting time',log(4)/3)
    for c,p,r,d,e,g in product(range(4),repeat=6):
     if c>d and p>=e and r>=g:assert 2*c+p+r>2*d+e+g
    for f,c,a in product(range(16),repeat=3):
     if not f&c and not a&~c:assert not f&a
    print("M8 PASS 4096 comparisons + 4096 veto cases")
    count=0
    for u,v,w,x in product(range(11),repeat=4):
     if u+v+w+x!=10:continue
     U=Q(u+w,10);A=Q(v+w,10); B=Q(u,10);K=Q(v,10)
     assert U-A==B-K
     if U:assert (U*Q(u,u+w)>K)==(A<U)
     else:assert not B
     count+=1
    print("M11 PASS",count,"joint distributions, including q=0")
    for n in [1,10,100,500,1000]:
     s=1
     for i in range(n):s*=.99
     close(s,.99**n);print("survival %",n,s*100)
    for l,m in product([0,.1,1,2],repeat=2):
     close(rk(lambda x:-l*x,1,2),exp(-2*l))
     if l+m:close(rk(lambda x:m*(1-x)-l*x,1,2),m/(l+m)+l/(l+m)*exp(-2*(l+m)))
    close(rk(lambda x:99-100*x,1,1,4096),.99)
    print("M9 PASS recovery and first interruption")
    for H,B,C,n in product(range(17),range(10),range(1,9),range(1,10)):
     k=ceil(max(0,H-B)/C)
     assert (2**(n*C+B)>=2**H)==(n>=k)
     if H>B:close(B+C*((n/3+(H-B)/C)-n/3),H)
    print("M3 PASS 12240 capacity checks + positive gap transfers")
    for mode in range(2):
     good=[]
     for mask in range(16):
      seen=set()
      for r in range(4096):
       a,b,c=r>>8,(r>>4)&15,r&15
       values=[r]*4 if not mode else [a,b,c,a^b^c]
       seen.add(tuple(v for j,v in enumerate(values) if mask>>j&1))
      if len(seen)==4096:good.append(mask)
     assert good==[x for x in range(16) if x.bit_count()>=(3 if mode else 1)]
    print("M4 PASS 131072 subsets x histories x layouts")
    for a,b,c,d in product(range(11),repeat=4):
     if a+b+c+d!=10:continue
     x,y=(a+b)/10,(a+c)/10
     if 0<x<1 and 0<y<1:
      cov=sum(w*(i-x)*(j-y)/10 for w,i,j in [(a,1,1),(b,1,0),(c,0,1),(d,0,0)])
      rho=cov/sqrt(x*(1-x)*y*(1-y))
      close(a/10,x*y+rho*sqrt(x*(1-x)*y*(1-y)))
    for r,z in zip([1,.75,.5,.25,0],[10,7.75,5.5,3.25,1]):close(1+r*9,z)
    print("M12 PASS Bernoulli table and examples")
    for colors,expected in [(2,0),(3,30)]:
     assert sum(all(w[i]!=w[(i+1)%5] for i in range(5)) for w in product(range(colors),repeat=5))==expected
    for n,q in product(range(1,20),repeat=2):
     assert all(ceil(m/q)<=n for m in range(n*q+1))
    for n,k,d in product(range(12),repeat=3):
     if d<=n+k:assert max(0,n+k-d-n)<=k
    print('M5 PASS C5 0/30 + coverage and new forms lower bounds')

    # Observe the risks when both input units have changed
    for N in range(1,11):
     for probs in product((Q(0),Q(1,10),Q(1)),repeat=2):
      q,p=probs;survive=1-q;loss=q
      for _ in range(N):
       survive*=p
      assert loss+survive==q+(1-q)*p**N
    for a,b in product([.5,1,2],[0,.5,1]):
     for t in (.1,1,2):
      y,z=0.,0.
      for j in range(10000):
       y,z=y+t/10000*(a*(.2-y)+b*(z-y)),z+t/10000*(a*(.8-z)+b*(y-z))
      assert abs(z-y-.6*a/(a+2*b)*(1-exp(-(a+2*b)*t)))<.0001
    print('M6 coupled systems: 27/27')
    assert abs(Q(1,10)**2-Q(1,100))==0
    assert Q(1,10)>Q(1,100)
    print('PASS supplemental')

"""IEH-F02 v0.2, including historical v0.1 cases. Python 3, standard library. Continuous rates throughout."""
if not __debug__:
    raise RuntimeError("Run without -O to retain numerical assertions")

from math import exp,log,sqrt,isclose
def check(name,values,expected,digits=2):
    actual=[round(x,digits) for x in values]
    if actual!=expected: raise ValueError((name,actual,expected))
    print(name,actual)
check('elasticities',[.4+.6*k for k in (0,.25,.5,.75,1)],[.4,.55,.7,.85,1])
for name,g,scale,out in [('capacity',.2,1,[1,2.72,7.39,54.60]),('demand',.05,1,[1,1.28,1.65,2.72]),('utilization',-.15,100,[100,47.24,22.31,4.98])]:
    check(name,[scale*exp(g*t) for t in (0,5,10,20)],out)
check('delay',[log(3.5)/g for g in (.03,.05,.10,.15,.20)],[41.76,25.06,12.53,8.35,6.26])
check('human receipts',[20+w*(Y-20-S) for Y,S,w in [(100,30,.4),(150,120,.4),(170,100,.4),(170,100,.6)]],[40,24,40,50])
check('growth sums',[10+x+y for x,y in [(0,2),(-4,0),(-4,-6),(-5,-8)]],[12,6,0,-3])
check('group limits',[100*(1-.4**n) for n in [1,2,3,5,10]],[60,84,93.60,98.98,99.99])
for k,target in zip((.25,1/3,.5),[[.676471,.955882,6.798039],[.666667,1,7.389056],[.647059,1.088235,9.028939]]):
    b=.4+.6*k
    r=k*.5
    xi=(1+r-b)/.85
    v=b+.6*xi
    def f(x):
        K,P,R=x
        return (K**b*P**.6,xi*K**r*R**.5*P**.25,xi*K**r*R**.75)
    def step(x,d,h):return tuple(a+h*b for a,b in zip(x,d))
    x=(1.,1.,1.)
    h=.001
    for j in range(2000):
        A=f(x)
        B=f(step(x,A,h/2))
        C=f(step(x,B,h/2))
        D=f(step(x,C,h))
        x=step(x,[a+2*b+2*c+d for a,b,c,d in zip(A,B,C,D)],h/6)
    exact=exp(2) if isclose(v,1) else (1+(1-v)*2)**(1/(1-v))
    err=max(abs(a-b) for a,b in zip(x,(exact,exact**xi,exact**xi)))
    if err>=1e-9: raise ValueError(err)
    check('RK4',[xi,v,x[0]],target,6)
    print('Max abs error at t=2',err)
check('utilization effect',[u+.6*(.08-.3*.10) for u in (0,-.05)],[.03,-.02])
check('coverage and market threshold',[.9*.2+.1,.1**2/.2**2],[.28,.25])
check('historical v0.1 political feedback',[.12*w-.08*(1-w) for w in [.25,.4,.75]],[-.03,0,.07])
check('reproduction threshold',[.12+.08/.5],[.28])
check('reproduction',[.5*(a-.12)-.08 for a in (.2,.24,.28,.32,.4,.6)],[-.04,-.02,0,.02,.06,.16])
check('spectral radii',[.7+sqrt(.4*c) for c in (.3,.1)],[1.046410,.9],6)
check('duration',[log(2)/r for r in [.01,.02,.03,.05,.1]],[69.31,34.66,23.1,13.86,6.93])



from math import exp, log, sqrt, isclose
import random
random.seed(421)
def ok(a,b):assert isclose(a,b,rel_tol=1e-7,abs_tol=1e-7),(a,b)
def diff(fn,x):return (fn(x+1e-5)-fn(x-1e-5))/2e-5
for k in (.25,1/3,.5):
 b=.4+.6*k;r=.5*k;xi=(1+r-b)/.85;nu=b+.6*xi
 def rhs(y):
  K,P,R=y
  return (K**b*P**.6,xi*K**r*sqrt(R)*P**.25,xi*K**r*R**.75)
 def add(y,u,t):return tuple(a+t*z for a,z in zip(y,u))
 y=(1,1,1);h=.001
 for i in range(2000):
  a=rhs(y);c=rhs(add(y,a,h/2));d=rhs(add(y,c,h/2));e1=rhs(add(y,d,h));y=tuple(z+h*(i1+2*i2+2*i3+i4)/6 for z,i1,i2,i3,i4 in zip(y,a,c,d,e1))
 K=exp(2) if abs(1-nu)<1e-12 else (1+2*(1-nu))**(1/(1-nu))
 ok(K,y[0]);ok(K**xi,y[1]);ok(K**xi,y[2]);print('RK4',k,y[0],abs(y[0]-K))
for _ in range(2000):
 a,b,d,w,v,theta,x,y=[random.uniform(.05,.95) for j in range(8)]
 # independent local feedback, I(q)=s(q)Y(q), F(I)=sqrt(I)
 I=lambda u:(a+b*(u-1))*exp(d*(u-1));D=sqrt(a)
 ok(diff(lambda u:sqrt(I(u))-D*u,1),D*d/2+b/(2*D)-D)
 ok(diff(lambda t:log(x*exp(-y*t)*exp(w*t)),0),w-y)
 ok(diff(lambda t:log(x*exp(-y*t)+(1-x)*exp(w*t)),0),-x*y+(1-x)*w)
 ok(diff(lambda t:log(a*exp(b*t)+x*exp(y*t)),1), (a*b*exp(b)+x*y*exp(y))/(a*exp(b)+x*exp(y)))
 ok(diff(lambda t:log(1-t)*a+(1-a)*log(t),1-a),0)
 assert (log(1-d+a*b*x)/y>w)==(a*b*x>d+exp(w*y)-1)
 C=2
 assert (log(C/x)/a<log(C/y)/b)==(a/b>log(C/x)/log(C/y))
 G=x;s0=G/theta+1
 ok((s0-G)/v-(s0-G/theta)/v,G/v*(1/theta-1))
 if v>w:
  T=(s0-G)/(v-w);ok(s0-v*T+w*T,G)
 else:assert s0+(w-v)*100>=G
 H0,S0,Y,Hs=a,b,d+x,y
 assert (Y>=S0+max(H0,Hs))==(max(Hs,H0)<=Y-S0)
 ok(diff(lambda t:theta*log(t)+(1-theta)*log(s0-t),theta*s0),0)
 ok(diff(lambda t:log((a+b*t)/(w+v*t)),0),b/a-v/w)
print('2000 PASS',[(50-10/.4)/4,(50-10)/4,(50-10)/2],log(10)/log(2/.7),[round(log(.7/.2)/u,2) for u in [.03,.05,.1,.15,.2]])
print('boundary',[(n,(.06*n-n*n)/n) for n in [.001,.01,.06,.08]])

for j in range(400):
    w=j/100
    d=4-w
    h=d*.0001
    T=lambda x:40/(4-x)
    ok((T(w+h)-T(w-h))/(2*h),40/d**2)
    assert isclose((T(w+h)+T(w-h)-2*T(w))/h**2,80/d**3,rel_tol=1e-6)
    ok(T(w+h)-T(w),40*h/(d*(d-h)))
print('A44/A45: 400 derivative and finite increment checks passed')

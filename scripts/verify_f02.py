"""IEH-F02 v0.1. Python 3, standard library. Continuous rates throughout."""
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
check('political feedback',[.12*w-.08*(1-w) for w in [.25,.4,.75]],[-.03,0,.07])
check('reproduction threshold',[.12+.08/.5],[.28])
check('reproduction',[.5*(a-.12)-.08 for a in (.2,.24,.28,.32,.4,.6)],[-.04,-.02,0,.02,.06,.16])
check('spectral radii',[.7+sqrt(.4*c) for c in (.3,.1)],[1.046410,.9],6)
check('duration',[log(2)/r for r in [.01,.02,.03,.05,.1]],[69.31,34.66,23.1,13.86,6.93])
print('PASS')

"""Synthetic illustrations for IEH-F01. Run with Python 3.9+ without -O."""
from itertools import combinations, product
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
    print("A3: 4096 histories x 16 subsets x 2 layouts. All checks passed.")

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
    print("A4: three trajectories, limiting gaps, rates, hitting time and derivatives passed.")

def verify_graph():
    def proper(k):
        return sum(all(row[i] != row[(i+1)%5] for i in range(5))
                   for row in product(range(k),repeat=5))
    check([proper(2),proper(3)] == [0,30])
    print("A5: five-cycle has 0 proper two-colorings and 30 proper three-colorings.")

if __name__ == "__main__":
    verify_storage()
    verify_dynamics()
    verify_graph()

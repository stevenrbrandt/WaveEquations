from math import log2

import numpy as np

from methodlab.Params import Params
from methodlab.evolvers import *
from methodlab.problems.exponential import Exponential
from simulation import RunSimulation

params = Params(
    evolver=RK42b(),
    problem=Exponential(),
    order=4,
    tmax=2.0,
    print_every=.3
)
def converge(params):
    cf = params.cf1
    run = RunSimulation(params, cf=cf)
    assert run["worked"]

    params2 = params.copy()
    params2.points = 2*params.points
    params2.fix_steps = 2*params.fix_steps
    run2 = RunSimulation(params2,cf=cf)
    assert run2["worked"]

    params4 = params.copy()
    params4.points = 4*params.points
    params4.fix_steps = 4*params.fix_steps
    run4 = RunSimulation(params4, cf=cf)
    assert run4["worked"]

    level = run["level"]
    level2 = run2["level"]
    level4 = run4["level"]

    outv = level.zeros()

    sumv = 0
    sumn = 0

    for i in range(level.n):
        i2 = 2*i
        i4 = 4*i
        u = level.data["u"]
        x = level.x
        u2 = level2.data["u"]
        x2 = level2.x
        u4 = level4.data["u"]
        x4 = level4.x
        assert x[i] == x2[i2]
        assert x[i] == x4[i4]
        # f(n) = x0 + k*(1/2)**n
        # f(4) - f(2) = k*(1/2)**4 - k*(1/2)**2 = k*(1/2)**2*((1/2)**2 - 1)
        # f(2) - f(1) = k*(1/2)**2 - k*(1/2)**1 = k*(1/2)**1*((1/2)
        try:
            c = log2((u2[i2]-u[i])/(u4[i4]-u2[i2]))
            if np.isnan(c) or np.isinf(c):
                raise ValueError()
            outv[i] = c
            sumv += c
            sumn += 1
        except ValueError:
            outv[i] = float("nan")
    if sumn == 0:
        avg = 0
    else:
        avg = sumv/sumn
    # plt.ylim(avg-2, avg+2)
    # plt.plot(level.x, outv, label=params["evolver"])
    # plt.plot(level.x, np.ones_like(level.x)*avg, label=("avg: %.1f" % avg))
    # plt.legend()
    # plt.show()
    return avg, sumn

def converge_all(params):
    for evolver in all_evolvers:
        p = params.copy()
        p.evolver = evolver()
        all_steps = []
        name = p.evolver.__class__.__name__
        for n in range(10,100,10):
            p.fix_steps = n
            avg, sumn = converge(p)
            if sumn > 0:
                all_steps.append(avg)
        if len(all_steps) > 0:
            print(f"{name} converged to:", all_steps[len(all_steps)//2])
        else:
            print(f"{name} did not converge")

converge_all(params)
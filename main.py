import numpy as np

from evofactory import MakeEvo
from level import level
from wave1 import Wave1
from problemfactory import MakeProblem
from simulation import RunSimulation

params = {
    "evolver": "RK493s_star",
    "tmax": 2,
    "print_every": .2,
    "order": 4,
    "problem": "Wave1Standing",
    "cf1": .01,
    "cf2": 5,
    "points": 1000,
    "xmax": 1.0,
    "xmin": -1.0
}

def set_steps(params, cf):
    xmax = params["xmax"]
    xmin = params["xmin"]
    npoints = params["points"]
    dx = (xmax-xmin)/npoints
    dt = cf*dx
    steps = params["steps"] = int(params["tmax"]/dt)
    every = params["every"] = int(params["print_every"]/dt)
    # print("steps/every:", steps, every)
    return steps

def plot_it(params):
    lev = level(params["points"], xmin=params["xmin"], xmax=params["xmax"], order=params["order"])
    pp = MakeProblem(params["problem"], lev)
    cf = params["cf1"]
    set_steps(params, cf)
    steps = params["steps"]
    every = params["every"]

    evolver = MakeEvo(params["evolver"],cf)

    pp.initialize()
    sim_time = 0

    import matplotlib.pyplot as plt
    for step in range(steps):
        evolver.update(pp)
        sim_time += cf*lev.dx
        if every == 0 or step % every == every-1:
            plt.plot(lev.x, lev.data["u"], label="step=%d, %.1f" % (step,sim_time))
    plt.legend()
    plt.show()

def locate_cf(params):
    cf1 = params["cf1"]
    cf2 = params["cf2"]
    evo1 = MakeEvo(params["evolver"],cf1)
    evo2 = MakeEvo(params["evolver"],cf2)
    #steps = params["steps"]
    evoname = params["evolver"]
    #steps = set_steps(params, cf1)
    #assert find_cf(evo1, params) == steps-1, f"{evoname} did not work for cf={cf1}"
    steps = set_steps(params, cf2)
    assert RunSimulation(evo2, params) != steps - 1, f"{evoname} did worked for cf={cf2}"
    while cf2 - cf1 > 1e-6:
        cf = 0.5*(cf1 + cf2)
        steps = set_steps(params, cf)
        n = RunSimulation(MakeEvo(evoname, cf), params)
        print(n,"/",steps-1," -> ", cf, sep="")
        if n == steps-1:
            cf1 = cf
        else:
            cf2 = cf
    print("cf1, cf2:", cf1, cf2)
    return cf1, cf2

cf1, cf2 = locate_cf(params)
params["cf1"] = cf1
stages = MakeEvo(params["evolver"],cf1).stages_needed()
print(params["evolver"],"->","stages:",stages,"ecf:",cf1/stages)
plot_it(params)


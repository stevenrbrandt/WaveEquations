import numpy as np

from level import level
from problemfactory import MakeProblem

def set_steps(params, cf):
    if "fix_steps" in params:
        params["steps"] = params["fix_steps"]
        return params["steps"]

    xmax = params["xmax"]
    xmin = params["xmin"]
    npoints = params["points"]
    dx = (xmax-xmin)/npoints
    dt = cf*dx
    steps = params["steps"] = int(params["tmax"]/dt)
    every = params["every"] = int(params["print_every"]/dt)
    # print("steps/every:", steps, every)
    return steps

def RunSimulation(evolver, params):
    lev = level(params["points"], xmin=params["xmin"], xmax=params["xmax"], order=params["order"])
    pp = MakeProblem(params["problem"], lev)

    pp.initialize()
    sim_time = 0
    set_steps(params, evolver.cf)
    steps = params["steps"]

    out = {
        "steps": steps,
        "evolver": evolver,
        "problem": pp,
        "level": pp.lev
    }
    for step in range(steps):
        evolver.update(pp)
        sim_time += evolver.cf*lev.dx
        u = lev.data["u"]
        if not pp.valid():
            out["worked"] = False
            out["step"] = step
            return out

    out["worked"] = True
    out["step"] = steps
    return out
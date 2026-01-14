import numpy as np

from level import level
from problemfactory import MakeProblem


def RunSimulation(evolver, params):
    lev = level(params["points"], xmin=params["xmin"], xmax=params["xmax"], order=params["order"])
    pp = MakeProblem(params["problem"], lev)

    pp.initialize()
    sim_time = 0
    steps = params["steps"]

    for step in range(steps):
        evolver.update(pp)
        sim_time += evolver.cf*lev.dx
        u = lev.data["u"]
        if not pp.valid():
            return step
    return step
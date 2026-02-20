from methodlab.Params import Params
from methodlab.levels.level1 import level1
from methodlab.problems.problemfactory import MakeProblem

def set_steps(params:Params, cf):
    if params.fix_steps is not None:
        params.steps = params.fix_steps
        return params.steps

    xmax = params.xmax
    xmin = params.xmin
    npoints = params.points
    dx = (xmax-xmin)/npoints
    dt = cf*dx
    steps = params.steps = int(params.tmax/dt)
    every = params.every = int(params.print_every/dt)
    # print("steps/every:", steps, every)
    return steps

def RunSimulation(params:Params, cf:float):
    evolver = params.evolver
    pp = params.problem

    pp.initialize(params)
    lev = pp.lev
    sim_time = 0
    set_steps(params, cf)
    steps = params.steps

    out = {
        "steps": steps,
        "evolver": evolver,
        "problem": pp,
        "level": pp.lev
    }
    dt = cf*lev.dx
    #print(">> dt:",dt,"dx:",lev.dx,"cf:",cf)
    for step in range(steps):
        evolver.update(pp, cf)
        sim_time += dt
        if not pp.valid(sim_time):
            out["worked"] = False
            out["step"] = step
            return out

    out["worked"] = True
    out["step"] = steps
    out["time"] = sim_time
    return out
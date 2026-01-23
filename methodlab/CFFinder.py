from methodlab.Params import Params
from methodlab.evolvers import *
from methodlab.problems.wave1 import Wave1
from methodlab.problems.wave1standing import Wave1Standing
from simulation import RunSimulation, set_steps

params = Params(
    evolver=RK43(),
    problem=Wave1(),
    order=4,
    tmax=2.0,
    cf1=.05,
    print_every=.3
)

def plot_it(params:Params):
    cf = params.cf1
    evolver = params.evolver
    pp = params.problem

    pp.initialize(params)
    lev = pp.lev
    sim_time = 0
    set_steps(params, cf)
    steps = params.steps

    every = params.every
    import matplotlib.pyplot as plt
    for step in range(steps):
        evolver.update(pp, cf)
        assert pp.valid()
        sim_time += cf*lev.dx
        if every == 0 or step % every == every-1:
            plt.plot(lev.x, lev.data["u"], label="step=%d, %.1f" % (step,sim_time))
    plt.legend()
    plt.show()

def locate_cf(params, verbose:bool=False):
    cf1 = params.cf1
    cf2 = params.cf2
    evoname = params.evolver.__class__.__name__
    set_steps(params, cf2)
    assert not RunSimulation(params, cf2)["worked"], f"{evoname} worked for cf={cf2}"
    worked_ever = False
    while cf2 - cf1 > 1e-6:
        cf = 0.5*(cf1 + cf2)
        steps = set_steps(params, cf)
        run = RunSimulation(params, cf)
        if verbose:
            print(run["step"],"/",steps-1," -> ", cf, sep="")
        if run["worked"]:
            cf1 = cf
            worked_ever = True
        else:
            cf2 = cf
    if not worked_ever:
        return -1, -1
    if verbose:
        print("cf1, cf2:", cf1, cf2)
    return cf1, cf2

for evolver in all_evolvers:
    p = params.copy()
    p.evolver = evolver()
    cf1, cf2 = locate_cf(p)
    stages = p.evolver.stages_needed()
    print(p.evolver.__class__.__name__,"->","cf:",cf1,"stages:",stages,"ecf:",cf1/stages)
#plot_it(params)


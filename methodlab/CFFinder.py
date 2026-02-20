import json

from methodlab.Params import Params
from methodlab.evolvers import *
from methodlab.levels.level1 import level1
from methodlab.problems import *
from simulation import RunSimulation, set_steps
from termcolor import colored
import os
os.environ["FORCE_COLOR"]="1"

params = Params(
    evolver=RK42(),
    problem=Wave1Standing(),
    order=4,
    tmax=2.0,
    cf1=.1,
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
    terminate = False
    for step in range(steps):
        evolver.update(pp, cf)
        sim_time += cf*lev.dx
        if not pp.valid(sim_time):
            print("Early termination.")
            terminate = True
        if every == 0 or step % every == every-1 or terminate:
            if type(lev) == level1:
                ut, vt = pp.eval_uv(sim_time)
                plt.plot(lev.x, lev.data["u"]-ut, label="step=%d, %.1f" % (step+1,sim_time))
            else:
                n = params.points//2
                #ut, vxt, vyt, vzt = pp.eval_uv(sim_time)
                plt.plot(lev.x[:,n,n], lev.data["u"][:,n,n], label="step=%d, %.3f" % (step+1,sim_time))
        if terminate:
            break
    plt.legend()
    plt.show()

def locate_cf(params, verbose:bool=False):
    cf1 = params.cf1
    cf2 = params.cf2
    evoname = params.evolver.__class__.__name__
    set_steps(params, cf2)
    assert not RunSimulation(params, cf2)["worked"], f"{evoname} worked for cf={cf2}"
    worked_ever = False
    while cf2 - cf1 > 1e-4:
        cf = 0.5*(cf1 + cf2)
        steps = set_steps(params, cf)
        run = RunSimulation(params, cf)
        if verbose:
            if worked_ever or run["worked"]:
                color = "green"
            else:
                color = "red"
            print(run["step"],"/",steps-1," -> ", cf, " worked:=", colored(run["worked"], color), sep="")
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

if __name__ == "__main__":
    params.points = 80
    # params.tol = 10
    params.problem = Wave3Ord1()
    params.tmax = 3
    params.print_every = .33
    params.cf1 = .01
    params.cf2 = 4
    params.evolver = RK4() #RK43par(0.54322837, 0.41926505, 1.07440417)
    all = False
    if all:
        meta = {
            "params":params.map(),
            "methods":{}
        }
        for evolver in all_evolvers[3:]:
            p = params.copy()
            p.evolver = evolver()
            cf1, cf2 = locate_cf(p)
            stages = p.evolver.stages_needed()
            meta["methods"][str(p.evolver)] = {"stages": stages, "cf1": cf1, "cf2": cf2}
            print(p.evolver.__class__.__name__,"->","cf:",cf1,"stages:",stages,"ecf:",cf1/stages)
        import hashlib

        name_str = str(params)
        md5_hash = hashlib.md5(name_str.encode())
        hex_digest = md5_hash.hexdigest()
        fname = f"cff-log-{hex_digest}.txt"

        data_str = json.dumps(meta, indent=2, sort_keys=True)

        with open(fname, "w") as f:
            f.write(data_str)
    else:
        if True:
            print(str(params))
            cf1, cf2 = locate_cf(params, verbose=True)
            stages = params.evolver.stages_needed()
            print(params.evolver.__class__.__name__,"->","cf:",cf1,"stages:",stages,"ecf:",cf1/stages)
        else:
            params.cf1=1.29
            params.tol=.1
            params.xmin=-.5
            params.xmax=.5
            params.print_every=.1
            plot_it(params)
from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem


class RK3(Evolver):
    def __init__(self):
        Evolver.__init__(self)

    def stages_needed(self) ->int:
        return 3

    def update(self, problem:PhysicalProblem, cf:float):
        lev = problem.lev
        dt = lev.dx*cf
        vars = problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"] = lev.data[lhs].copy()
            k1 = dt*lev.data[rhs]
            lev.data[lhs+"_k1"] = k1
            lev.data[lhs] = save + 0.5*k1 # y2
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k2 = dt*lev.data[rhs]
            lev.data[lhs+"_k2"] = k2
            k1 = lev.data[lhs+"_k1"]
            lev.data[lhs] = save + 2*k2 - k1 # y3
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k3 = dt*lev.data[rhs]
            k1 = lev.data[lhs+"_k1"]
            k2 = lev.data[lhs+"_k2"]
            lev.data[lhs] = save + (k1+4*k2+k3)/6

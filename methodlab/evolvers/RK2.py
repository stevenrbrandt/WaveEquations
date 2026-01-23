from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem


class RK2(Evolver):
    def __init__(self):
        Evolver.__init__(self)

    def stages_needed(self) ->int:
        return 2

    def update(self, problem:PhysicalProblem, cf:float):
        lev = problem.lev
        dt = lev.dx*cf
        vars = problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"] = lev.data[lhs].copy()
            k1 = dt*lev.data[rhs]
            lev.data[lhs+"_k1"] = k1
            lev.data[lhs] = save + k1 # y2
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k2 = dt*lev.data[rhs]
            k1 = lev.data[lhs+"_k1"]
            lev.data[lhs] = save + 0.5*(k1+k2)

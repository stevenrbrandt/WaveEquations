import numpy as np

from Evolver import Evolver
from Physics import PhysicalProblem
from level import level

class RK2(Evolver):
    def __init__(self, cf:float):
        Evolver.__init__(self, cf)

    def stages_needed(self) ->int:
        return 3

    def update(self, problem:PhysicalProblem):
        lev = problem.lev
        dt = lev.dx*self.cf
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

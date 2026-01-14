from Evolver import Evolver
from Physics import PhysicalProblem

class Euler(Evolver):
    def __init__(self, cf:float):
        Evolver.__init__(self, cf)

    def update(self, problem:PhysicalProblem):
        vars = problem.calc_rhs()
        lev = problem.lev
        dt = lev.dx*self.cf
        for lhs, rhs in vars.items():
            lev.data[lhs] += dt*lev.data[rhs]

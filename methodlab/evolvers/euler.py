from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem

class Euler(Evolver):
    def __init__(self):
        Evolver.__init__(self)

    def update(self, problem:PhysicalProblem, cf:float):
        vars = problem.calc_rhs()
        lev = problem.lev
        dt = lev.dx*cf
        for lhs, rhs in vars.items():
            lev.data[lhs] += dt*lev.data[rhs]

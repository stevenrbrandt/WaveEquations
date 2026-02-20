from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem


class RK43par(Evolver):
    def __init__(self,b1:float, b2:float, b3:float):
        Evolver.__init__(self)
        self.b1 = b1
        self.b2 = b2
        self.b3 = b3

    def stages_needed(self) ->int:
        return 4

    def update(self, problem:PhysicalProblem, cf:float):
        lev = problem.lev
        dt = lev.dx*cf
        vars = problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"] = lev.copy(lhs)
            k1 = dt*lev.data[rhs]
            lev.data[lhs+"_k1"] = k1
            lev.data[lhs] = save + self.b1*k1 # y2
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k2 = dt*lev.data[rhs]
            lev.data[lhs+"_k2"] = k2
            lev.data[lhs] = save + self.b2*k2 # y3
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k3 = dt*lev.data[rhs]
            lev.data[lhs+"_k3"] = k3
            lev.data[lhs] = save + self.b3*k3 # y4
        problem.calc_rhs()
        b1 = self.b1
        b2 = self.b2
        b3 = self.b3
        c2 = (-3*b2 + 3*b2**2 + b1*(2 - 3*b3) + b3)/ (6*b1*(b1**2 + b2**2 - b1*(b2 + b3)))
        c3 = (b1 + 2*b2 - 3*b1*b2 - b3)/(6*b2*(b1**2 + b2**2 - b1*(b2 + b3)))
        c4 = (-3*b1 + 3*b1**2 + b2)/(6*b3*(b1**2 + b2**2 - b1*(b2 + b3)))
        c1 = 1 - c2 - c3 - c4
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k4 = dt*lev.data[rhs]
            k1 = lev.data[lhs+"_k1"]
            k2 = lev.data[lhs+"_k2"]
            k3 = lev.data[lhs+"_k3"]
            lev.data[lhs] = save + (k1+2*k2+2*k3+k4)/6

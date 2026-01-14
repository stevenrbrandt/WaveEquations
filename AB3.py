from Evolver import Evolver
from Physics import PhysicalProblem
from RK3 import RK3


class AB3(Evolver):
    def __init__(self, cf:float):
        Evolver.__init__(self, cf)

    def update(self, problem:PhysicalProblem):
        lev = problem.lev
        dt = lev.dx*self.cf
        vars = problem.calc_rhs()
        for var in vars:
            break
        var_kp2 = f"{var}_kp2"
        var_kp1 = f"{var}_kp1"
        var_k1 = f"{var}_k1"
        if var_kp1 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp2"] = lev.data[f"{v}_kp1"]
        if var_k1 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp1"] = lev.data[f"{v}_k1"]
        if var_kp2 not in lev.data:
            RK3.update(self, problem)
            assert var_k1 in lev.data
            return
        #problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs]
            k1 = dt*lev.data[rhs]

            lev.data[lhs+"_k1"] = k1
            kp1 = lev.data[lhs+"_kp1"]
            kp2 = lev.data[lhs+"_kp2"]
            lev.data[lhs] = save + 5/12*kp2 - 16/12*kp1 +23/12*k1


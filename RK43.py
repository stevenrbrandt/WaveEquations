from Evolver import Evolver
from Physics import PhysicalProblem
from RK4 import RK4


class RK43(Evolver):
    def __init__(self, cf:float):
        Evolver.__init__(self, cf)

    def stages_needed(self) ->int:
        return 2

    def update(self, problem:PhysicalProblem):
        b0  = -85/1416
        b1  = 131/408
        b2  = -29/24
        b3  = 15625/8024
        a30 = 2511/62500
        a31 = -2268/15625
        a32 = 29061/62500

        lev = problem.lev

        dt = lev.dx*self.cf
        vars = problem.calc_rhs()
        var = list(vars.keys())[0]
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
            # problem.calc_rhs()
            # for lhs, rhs in vars.items():
            #     lev.data[lhs+"_k1"] = dt*lev.data[rhs]
            RK4.update(self, problem)
            return
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"] = lev.data[lhs].copy()
            k1 = dt*lev.data[rhs]
            lev.data[lhs+"_k1"] = k1
            kp1 = lev.data[lhs+"_kp1"]
            kp2 = lev.data[lhs+"_kp2"]
            lev.data[lhs] = save + a30*kp2 + a31*kp1 + a32*k1# y2
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k2 = dt*lev.data[rhs]
            lev.data[lhs+"_k2"] = k2
            k1 = lev.data[lhs+"_k1"]
            kp1 = lev.data[lhs+"_kp1"]
            kp2 = lev.data[lhs+"_kp2"]
            kp1 = lev.data[lhs+"_kp1"]
            lev.data[lhs] = save + b0*kp2 + b1*kp1 + b2*k1 + b3*k2 # y3


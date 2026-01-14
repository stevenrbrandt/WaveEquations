from Evolver import Evolver
from Physics import PhysicalProblem
from RK4 import RK4


class AB4(Evolver):
    def __init__(self, cf:float):
        Evolver.__init__(self, cf)

    def update(self, problem:PhysicalProblem):
        lev = problem.lev
        dt = lev.dx*self.cf
        vars = problem.calc_rhs()
        for var in vars:
            break
        var_kp3 = f"{var}_kp3"
        var_kp2 = f"{var}_kp2"
        var_kp1 = f"{var}_kp1"
        var_k1 = f"{var}_k1"
        if var_kp2 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp3"] = lev.data[f"{v}_kp2"]
        if var_kp1 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp2"] = lev.data[f"{v}_kp1"]
        if var_k1 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp1"] = lev.data[f"{v}_k1"]
        if var_kp3 not in lev.data:
            RK4.update(self, problem)
            assert var_k1 in lev.data
            return
        for lhs, rhs in vars.items():
            save = lev.data[lhs]
            k1 = dt*lev.data[rhs]

            lev.data[lhs+"_k1"] = k1
            kp1 = lev.data[lhs+"_kp1"]
            kp2 = lev.data[lhs+"_kp2"]
            kp3 = lev.data[lhs+"_kp3"]
            lev.data[lhs] = save - 9/24*kp3 +37/24*kp2 - 59/24*kp1 + 55/24*k1
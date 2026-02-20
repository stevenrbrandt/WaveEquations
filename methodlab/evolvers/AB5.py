from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem
from methodlab.evolvers.RK4 import RK4


class AB5(Evolver):
    def __init__(self):
        Evolver.__init__(self)

    def update(self, problem:PhysicalProblem, cf:float):
        lev = problem.lev
        dt = lev.dx*cf
        vars = problem.calc_rhs()
        for var in vars:
            break
        var_kp4 = f"{var}_kp4"
        var_kp3 = f"{var}_kp3"
        var_kp2 = f"{var}_kp2"
        var_kp1 = f"{var}_kp1"
        var_k1 = f"{var}_k1"
        if var_kp3 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp4"] = lev.data[f"{v}_kp3"]
        if var_kp2 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp3"] = lev.data[f"{v}_kp2"]
        if var_kp1 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp2"] = lev.data[f"{v}_kp1"]
        if var_k1 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp1"] = lev.data[f"{v}_k1"]
        if var_kp4 not in lev.data:
            RK4.update(self, problem, cf)
            assert var_k1 in lev.data
            return
        for lhs, rhs in vars.items():
            save = lev.data[lhs]
            k1 = dt*lev.data[rhs]

            lev.data[lhs+"_k1"] = k1
            kp1 = lev.data[lhs+"_kp1"]
            kp2 = lev.data[lhs+"_kp2"]
            kp3 = lev.data[lhs+"_kp3"]
            kp4 = lev.data[lhs+"_kp4"]
            lev.data[lhs] = save + 1901/720*k1 - 1387/360*kp1 + 109/30*kp2 - 637/360*kp3 + 251/720*kp4
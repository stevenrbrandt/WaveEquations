from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem
from methodlab.evolvers.RK4 import RK4


class RK42(Evolver):
    def __init__(self):
        Evolver.__init__(self)

    def stages_needed(self) ->int:
        return 3

    def update(self, problem:PhysicalProblem, cf:float):
        b0  = -643/1536
        b1  = -4237/1092
        b2  = 38125/10752
        b3  = 4375/2496
        a20 = -49/1250
        a21 = 399/1250
        a30 = 7033/960000
        a31 = -217633/210000
        a32 = 5473/10752
        # print("coefs:",b0,b1,b2,b3, a20,a21,a30,a31,a32)

        lev = problem.lev

        dt = lev.dx*cf
        vars = problem.calc_rhs()
        var = list(vars.keys())[0]
        var_kp1 = f"{var}_kp1"
        var_k1 = f"{var}_k1"
        if var_k1 in lev.data:
            for v in vars:
                lev.data[f"{v}_kp1"] = lev.data[f"{v}_k1"]
        if var_kp1 not in lev.data:
            # for lhs, rhs in vars.items():
            #     k1 = lev.data[lhs+"_k1"] = dt*lev.data[rhs]
            #     lev.data[lhs] += k1
            RK4.update(self, problem, cf)
            return
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"] = lev.data[lhs].copy()
            k1 = dt*lev.data[rhs]
            lev.data[lhs+"_k1"] = k1
            kp1 = lev.data[lhs+"_kp1"]
            lev.data[lhs] = save + a20*kp1 + a21*k1 # y2
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k2 = dt*lev.data[rhs]
            lev.data[lhs+"_k2"] = k2
            k1 = lev.data[lhs+"_k1"]
            kp1 = lev.data[lhs+"_kp1"]
            lev.data[lhs] = save + a30*kp1 + a31*k1 + a32*k2 # y3
        problem.calc_rhs()
        for lhs, rhs in vars.items():
            save = lev.data[lhs+"_0"]
            k3 = dt*lev.data[rhs]
            k2 = lev.data[lhs+"_k2"]
            k1 = lev.data[lhs+"_k1"]
            kp1 = lev.data[lhs+"_kp1"]
            lev.data[lhs] = save + b0*kp1 + b1*k1 + b2*k2 + b3*k3


import numpy as np

from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem


class RK23star(Evolver):
    def __init__(self, cf:float):
        Evolver.__init__(self, cf)

    def stages_needed(self) ->int:
        return 3

    def update(self, problem:PhysicalProblem):
        lev = problem.lev
        dt = lev.dx*self.cf
        beta = [0, 0, 0]
        beta[1] = 3.4217876502651023e-1
        beta[2] = 3.6640216242653251e-1
        c = [0,0,0]
        c[1] = beta[0] = 7.2366074728360086e-1

        c[2] = 5.9236433182015646e-1

        gamma1 = [0, 0, 0]
        gamma1[0] = 0
        gamma1[2] = 1.1426980685848858
        gamma1[1] = -1.2664395576322218e-1

        gamma2 = [0, 0, 0]
        gamma2[2] = -8.2869287683723744e-2
        gamma2[1] = 6.5427782599406470e-1
        gamma2[0] = 1

        gamma3 = [0, 0, 0]

        delta = [0, 0, 0]
        delta[1] = 7.2196567116037724e-1
        delta[0] = 1

        m = 3

        for i in range(1,m+1):
            vars = problem.calc_rhs()
            for lhs, rhs in vars.items():
                if i == 1:
                    s1=lev.data[lhs]
                    s2=lev.data[lhs+"_s2"] = np.zeros_like(lev.data[lhs])
                    s3=lev.data[lhs+"_s3"] = lev.data[lhs].copy()
                else:
                    s1=lev.data[lhs]
                    s2=lev.data[lhs+"_s2"]
                    s3=lev.data[lhs+"_s3"]
                F1 = lev.data[rhs]
                s2 = s2 + delta[i-1]*s1
                s1 = gamma1[i-1]*s1 + gamma2[i-1]*s2 + gamma3[i-1]*s3 + beta[i-1]*dt*F1# *c[i-1]
                lev.data[lhs], lev.data[lhs+"_s2"] = s1, s2
            if i == m+1:
                for lhs, rhs in vars.items():
                    lev.data[lhs] = lev.data[lhs+"_s1"]
import numpy as np

from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem


class RK462s(Evolver):
    def __init__(self):
        Evolver.__init__(self)

    def stages_needed(self) ->int:
        return 6

    def update(self, problem:PhysicalProblem, cf:float):
        lev = problem.lev
        dt = lev.dx*cf

        delta = [
        1.000000000000000, -1.662080444041546, 1.024831293149243,
        1.000354140638651, 0.093878239568257,  1.695359582053809,
        0.392860285418747]

        beta = [
        0.000000000000000, 0.653858677151052, 0.258675602947738,
        0.802263873737920, 0.104618887237994, 0.199273700611894,
        0.318145532666168]

        gamma1 = [
        0.000000000000000, 0.000000000000000,  1.587969352283926,
        1.345849277346560, -0.088819115511932, 0.206532710491623,
        -3.422331114067989]

        gamma2 = [
            0.000000000000000, 1.000000000000000, 0.888063312510453,
            -0.953407216543495, 0.798778614781935, 0.544596034836750,
            1.402871254395165]

        m = 6

        for i in range(2,m+2):
            vars = problem.calc_rhs()
            for lhs, rhs in vars.items():
                if i == 2:
                    s1=lev.data[lhs+"_s1"] = np.zeros_like(lev.data[lhs])
                    s2=lev.data[lhs+"_s2"] = lev.data[lhs].copy()
                else:
                    s1=lev.data[lhs+"_s1"]
                    s2=lev.data[lhs+"_s2"]
                F1 = lev.data[rhs]
                s2 = s2 + delta[i-2]*s1
                s1 = gamma1[i-1]*s1 + gamma2[i-1]*s2 + beta[i-1]*dt*F1
                lev.data[lhs+"_s1"], lev.data[lhs+"_s2"] = s1, s2
                lev.data[lhs] = s1
            if i == m+1:
                for lhs, rhs in vars.items():
                    lev.data[lhs] = lev.data[lhs+"_s1"]


import numpy as np

from methodlab.evolvers.Evolver import Evolver
from methodlab.problems.Physics import PhysicalProblem


class RK35s_star(Evolver):
    def __init__(self):
        Evolver.__init__(self)

    def stages_needed(self) ->int:
        return 5

    def update(self, problem:PhysicalProblem, cf:float):
        lev = problem.lev
        dt = lev.dx*cf

        c = [0.0000000000000000e00,
2.3002859824852059e-01,
4.0500453764839639e-01,
8.9478204142351003e-01,
7.2351146275625733e-01]

        beta = [2.3002859824852059e-01,
3.0214498165167158e-01,
8.0256010238856679e-01,
4.3621618871511753e-01,
1.1292705979513513e-01]

        gamma1 = [0.0000000000000000e00,
2.5876919610938998e-01,
-1.3243708384977859e-01,
5.0556648948362981e-02,
5.6705507883024708e-01]

        gamma2 = [1.0000000000000000e00,
5.5284013909611196e-01,
6.7318513326032769e-01,
2.8031054965521607e-01,
5.5215115815918758e-01]

        gamma3 = [0.0000000000000000e00,
0.0000000000000000e00,
0.0000000000000000e00,
2.7525797946334213e-01,
-8.9505445022148511e-01]

        delta = [1.0000000000000000e00,
3.4076878915216791e-01,
3.4143871647890728e-01,
7.2292984084963252e-01,
0.0000000000000000e00]

        m = 5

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


import numpy as np

from methodlab.Params import Params
from methodlab.levels.level1 import level1
from methodlab.problems.Physics import PhysicalProblem


class Wave1(PhysicalProblem):
    def __init__(self)->None:
        PhysicalProblem.__init__(self)
        self.c = 1.0

    def initialize(self, params:Params)->None:
        self.lev = level1(params)
        k = 2.0*np.pi/(self.lev.xmax - self.lev.xmin)
        c = self.c
        off = .6
        u = self.lev.mk_field("u", np.sin(k*self.lev.x + off))
        v = self.lev.mk_field("v", c*k*np.cos(k*self.lev.x + off))
        return {"u":u, "v":v}

    def calc_rhs(self)->dict[str,str]:
        c = self.c
        self.lev.mk_field("u_rhs", self.lev.data["v"])
        self.lev.mk_field("v_rhs", c**2 * self.lev.divx2(self.lev.data["u"]))
        return {"u":"u_rhs", "v":"v_rhs"}

    def valid(self):
        return abs(np.max(self.lev.data["u"])-1) < 1e-3
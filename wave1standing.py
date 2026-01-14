import numpy as np

from Physics import PhysicalProblem
from level import level

class Wave1Standing(PhysicalProblem):
    def __init__(self, lev:level)->None:
        PhysicalProblem.__init__(self, lev)
        self.c = 1.0

    def initialize(self):
        k = 2.0*np.pi/(self.lev.xmax - self.lev.xmin)
        c = self.c
        t = 0
        u = self.lev.mk_field("u", np.sin(k*self.lev.x)*np.sin(k*c*t))
        v = self.lev.mk_field("v", c*k*np.sin(k*self.lev.x)*np.cos(k*c*t))
        return {"u":u, "v":v}

    def calc_rhs(self)->dict[str,str]:
        c = self.c
        self.lev.mk_field("u_rhs", self.lev.data["v"])
        self.lev.mk_field("v_rhs", c**2 * self.lev.divx2(self.lev.data["u"]))
        return {"u":"u_rhs", "v":"v_rhs"}

    def valid(self):
        data = self.lev.data["u"]
        return np.sum(np.abs(data - np.roll(data,1)))/self.lev.n < 1e-2

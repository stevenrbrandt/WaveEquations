import numpy as np

from methodlab.problems.Physics import PhysicalProblem
from methodlab.levels.level3 import level3


def same(x, y):
    return abs(x-y) < 1e-14

def check_periodicity(data:np.ndarray[np.float64], lev:level3):
    n = lev.n - 2*lev.ghosts
    i = 0
    while True:
        try:
            assert same(data[i], data[i+n]), f"data[{i}]={data[i]}, data[{i+n}]={data[i+n]}"
        except IndexError:
            break
        i += 1

class Wave13tanding(PhysicalProblem):
    def __init__(self, lev:level3)->None:
        PhysicalProblem.__init__(self, lev)
        self.c = 1.0

    def initialize(self):
        k = 2.0*np.pi/(self.lev.xmax - self.lev.xmin)
        c = self.c
        off = .6
        # u = sin(k*(x-c*t)), let c=1
        # du/dt = v
        # dv/dt = c**2 * (d/dx)**2 u
        t = 0
        u = self.lev.mk_field("u", np.sin(k*self.lev.x)*np.sin(k*self.lev.y)*np.sin(k*self.lev.z)*np.sin(k*c*t))
        v = self.lev.mk_field("v", c*k*np.sin(k*self.lev.x)*np.sin(k*self.lev.y)*np.sin(k*self.lev.z)*np.cos(k*c*t))
        return {"u":u, "v":v}

    def calc_rhs(self)->dict[str,str]:
        c = self.c
        self.lev.mk_field("u_rhs", self.lev.data["v"])
        self.lev.mk_field("v_rhs", c**2 * (self.lev.divx2(self.lev.data["u"]) +
                                           self.lev.divy2(self.lev.data["u"]) +
                                           self.lev.divz2(self.lev.data[""])))
        return {"u":"u_rhs", "v":"v_rhs"}
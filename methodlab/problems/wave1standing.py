import numpy as np

from methodlab.Params import Params
from methodlab.levels.level import level
from methodlab.problems.Physics import PhysicalProblem
from methodlab.levels.level1 import level1

class Wave1Standing(PhysicalProblem):
    def __init__(self)->None:
        PhysicalProblem.__init__(self)
        self.c = 1.0
        self.tol = 1.0

    def initialize(self, params:Params)->None:
        self.lev = level1(params)
        self.tol = params.tol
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

    def valid(self, t:float):
        data = self.lev.data["u"]
        #val = np.sum(np.abs(data - np.roll(data,1)))/self.lev.n
        #vtol = 1.0*self.tol
        k = 2.0*np.pi/(self.lev.xmax - self.lev.xmin)
        c = self.c
        error = data - c*k*np.sin(k*self.lev.x)*np.cos(k*c*t)
        val = np.sum(np.abs(error))
        print(">>",t,val)
        return val < 10*self.tol
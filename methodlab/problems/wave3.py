from typing import Tuple

import numpy as np

from methodlab.Params import Params
from methodlab.problems.Physics import PhysicalProblem
from methodlab.levels.level3 import level3

class Wave3(PhysicalProblem):
    def __init__(self)->None:
        PhysicalProblem.__init__(self)
        self.c = 1.0
        self.tol = 1.0

    def eval_uv(self, t:float)->Tuple[np.ndarray, np.ndarray]:
        k = 2.0*np.pi/(self.lev.xmax - self.lev.xmin)
        c = self.c
        w = np.sqrt(3) * k * c
        u = np.sin(k * self.lev.x) * np.sin(k * self.lev.y) * np.sin(k * self.lev.z) * np.sin(w * t)
        v = w*np.sin(k*self.lev.x)*np.sin(k*self.lev.y)*np.sin(k*self.lev.z)*np.cos(w*t)
        return u, v

    def initialize(self, params:Params)->None:
        self.lev=level3(params)
        self.tol = params.tol

        u0, v0 = self.eval_uv(0)
        u = self.lev.mk_field("u", u0)
        v = self.lev.mk_field("v", v0)
        return {"u":u, "v":v}

    def calc_rhs(self)->dict[str,str]:
        c = self.c
        self.lev.mk_field("u_rhs", self.lev.data["v"])
        self.lev.mk_field("v_rhs", c**2 * (self.lev.divx2(self.lev.data["u"]) +
                                           self.lev.divy2(self.lev.data["u"]) +
                                           self.lev.divz2(self.lev.data["u"])))
        return {"u":"u_rhs", "v":"v_rhs"}

    def valid(self, t:float):
        data = self.lev.data["u"]
        ut, vt = self.eval_uv(t)
        diff = data - ut
        val = np.sum(np.abs(diff))/self.lev.n**3
        tgoal = 1.0*self.tol
        result = val < tgoal
        # print("valid:",val,tgoal,result)
        return result
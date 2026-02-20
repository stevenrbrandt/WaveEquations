from typing import Tuple

import numpy as np

from methodlab.Params import Params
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

class Wave3Standing(PhysicalProblem):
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

        u0, v0 = self.eval_uv(0.0)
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
        val = 0.0
        for axis in range(3):
            val += np.sum(np.abs(data - np.roll(data,1, axis=axis)))/self.lev.n**3/3
        # print("val:", val, 1.0e-1*self.tol)
        return val < 1.0e-1*self.tol
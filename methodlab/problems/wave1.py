import numpy as np

from methodlab.Params import Params
from methodlab.levels.level1 import level1
from methodlab.problems.Physics import PhysicalProblem


class Wave1(PhysicalProblem):
    def __init__(self)->None:
        PhysicalProblem.__init__(self)
        self.c = 3**(.5)

    def eval_uv(self, t:float)->np.ndarray:
        k = 2.0*np.pi/(self.lev.xmax - self.lev.xmin)
        c = self.c
        off = .6
        u = np.sin(k*(self.lev.x - c*t) + off)
        v = -c*k*np.cos(k*(self.lev.x - c*t) + off)
        return u, v

    def initialize(self, params:Params)->None:
        self.lev = level1(params)
        self.tol = params.tol
        self.dt = self.lev.dx * params.cf1
        u0, v0 = self.eval_uv(0.0)
        u = self.lev.mk_field("u", u0)
        v = self.lev.mk_field("v", v0)
        return {"u":u, "v":v}

    def calc_rhs(self)->dict[str,str]:
        c = self.c
        self.lev.mk_field("u_rhs", self.lev.data["v"])
        self.lev.mk_field("v_rhs", c**2 * self.lev.divx2(self.lev.data["u"]))
        return {"u":"u_rhs", "v":"v_rhs"}

    def valid(self, t:float)->bool:
        # return abs(np.max(self.lev.data["u"])-1) < 1e-3
        data = self.lev.data["u"]
        ut, vt = self.eval_uv(t)
        diff = data - ut
        err = np.sum(np.abs(diff))/self.lev.n
        vtol = 1.0e-2*self.tol
        # print("err:",t,err,vtol)
        return err < vtol
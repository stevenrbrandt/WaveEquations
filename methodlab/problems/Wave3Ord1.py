from typing import Tuple

import numpy as np

from methodlab.Params import Params
from methodlab.problems.Physics import PhysicalProblem
from methodlab.levels.level3 import level3

class Wave3Ord1(PhysicalProblem):
    def __init__(self)->None:
        PhysicalProblem.__init__(self)
        self.c = 1.0
        self.tol = 1.0

    def eval_uv(self,t_:float)->Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        t0 = 0
        t = t_ + t0
        k = 2.0*np.pi/(self.lev.xmax - self.lev.xmin)
        self.k = k
        c = self.c
        w = np.sqrt(3) * k * c
        A = 1
        # du/dt = c del . v
        # dv/dt = c grad u
        # u =   -1*w*A*np.sin(k * self.lev.x) * np.sin(k * self.lev.y) * np.sin(k * self.lev.z) * np.sin(w * t)
        # vx = c*k*A*np.cos(k * self.lev.x) * np.sin(k * self.lev.y) * np.sin(k * self.lev.z) * np.cos(w * t)
        # vy = c*k*A*np.sin(k * self.lev.x) * np.cos(k * self.lev.y) * np.sin(k * self.lev.z) * np.cos(w * t)
        # vz = c*k*A*np.sin(k * self.lev.x) * np.sin(k * self.lev.y) * np.cos(k * self.lev.z) * np.cos(w * t)
        u  = A*w * np.cos(k*self.lev.x) * np.cos(k*self.lev.y) * np.cos(k*self.lev.z) * np.sin(w*t)/c
        vx = A*k * np.sin(k*self.lev.x) * np.cos(k*self.lev.y) * np.cos(k*self.lev.z) * np.cos(w*t)
        vy = A*k * np.cos(k*self.lev.x) * np.sin(k*self.lev.y) * np.cos(k*self.lev.z) * np.cos(w*t)
        vz = A*k * np.cos(k*self.lev.x) * np.cos(k*self.lev.y) * np.sin(k*self.lev.z) * np.cos(w*t)
        return u, vx, vy, vz

    def initialize(self, params:Params)->None:
        self.lev=level3(params)
        self.tol = params.tol

        u0, vx0, vy0, vz0 = self.eval_uv(0.0)

        u = self.lev.mk_field("u", u0)
        vx = self.lev.mk_field("vx", vx0)
        vy = self.lev.mk_field("vy", vy0)
        vz = self.lev.mk_field("vz", vz0)

        return {"u":u, "vx":vx, "vy":vy, "vz":vz}

    def calc_rhs(self)->dict[str,str]:
        c = self.c
        self.lev.mk_field("u_rhs",
                          c*self.lev.divx(self.lev.data["vx"]) +
                          c*self.lev.divy(self.lev.data["vy"]) +
                          c*self.lev.divz(self.lev.data["vz"]))
        self.lev.mk_field("vx_rhs", c*self.lev.divx(self.lev.data["u"]))
        self.lev.mk_field("vy_rhs", c*self.lev.divy(self.lev.data["u"]))
        self.lev.mk_field("vz_rhs", c*self.lev.divz(self.lev.data["u"]))
        n = self.lev.n//4
        return {"u":"u_rhs", "vx":"vx_rhs", "vy":"vy_rhs", "vz":"vz_rhs"}

    def valid(self, t:float):
        data = self.lev.data["u"]
        ut, vxt, vyt, vzt = self.eval_uv(t)
        diff = data - ut
        val = np.sum(np.abs(diff))/self.lev.n**3
        tgoal = 1.0e-1*self.tol
        result = val < tgoal
        # print("valid:",t,val,tgoal,result)
        return result
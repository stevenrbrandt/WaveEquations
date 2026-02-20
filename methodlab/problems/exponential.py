import numpy as np

from methodlab.Params import Params
from methodlab.levels.level0 import level0
from methodlab.problems.Physics import PhysicalProblem


class Exponential(PhysicalProblem):
    def __init__(self)->None:
        PhysicalProblem.__init__(self)

    def initialize(self, params:Params)->None:
        self.lev = level0()
        self.lev.dx = 1/params.points
        u = self.lev.mk_field("u", self.lev.ones())
        return {"u":u}

    def calc_rhs(self):
        alp = 150.0
        self.lev.mk_field("u_rhs", self.lev.data["u"]*alp)
        return {"u":"u_rhs"}

    def valid(self, tm:float):
        return True #self.lev.data["u"] < 10


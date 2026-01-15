import numpy as np

from Physics import PhysicalProblem
from evofactory import MakeEvo
from level import level


class Exponential:
    def __init__(self, lev:level)->None:
        PhysicalProblem.__init__(self, lev)

    def initialize(self):
        u = self.lev.mk_field("u", np.ones((self.lev.n,)))
        return {"u":u}

    def calc_rhs(self):
        alp = 1
        self.lev.mk_field("u_rhs", self.lev.data["u"]*alp)
        return {"u":"u_rhs"}

    def valid(self):
        return True


from methodlab.Params import Params
from methodlab.levels.level import level
from methodlab.levels.level0 import level0


class PhysicalProblem:
    def __init__(self)->None:
        self.lev = level0()

    def initialize(self, params:Params)->None:
        pass

    def calc_rhs(self):
        pass

    def valid(self, t:float)->bool:
        return False

    def __str__(self):
        return self.__class__.__name__




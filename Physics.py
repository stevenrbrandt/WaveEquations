import numpy as np
from level import level

class PhysicalProblem:
    def __init__(self, lev:level)->None:
        self.lev = lev

    def initialize(self):
        pass

    def calc_rhs(self):
        pass

    def valid(self):
        return False




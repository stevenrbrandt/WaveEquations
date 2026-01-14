from Physics import PhysicalProblem
from level import level

class Evolver:
    def __init__(self, cf:float):
        self.cf = cf
    def name(self)->str:
        pass
    def steps_needed(self)->int:
        return 1
    def stages_needed(self)->int:
        return 1
    def update(self, problem:PhysicalProblem)->level:
        assert False
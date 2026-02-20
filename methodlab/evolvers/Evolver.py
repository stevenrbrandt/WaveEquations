from methodlab.problems.Physics import PhysicalProblem
from methodlab.levels.level1 import level1

class Evolver:
    def __init__(self)->None:
        pass
    def name(self)->str:
        pass
    def steps_needed(self)->int:
        return 1
    def stages_needed(self)->int:
        return 1
    def update(self, problem:PhysicalProblem, cf:float)->level1:
        assert False
    def __str__(self):
        return self.__class__.__name__
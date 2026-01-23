from methodlab.problems.exponential import Exponential
from methodlab.problems.wave1 import Wave1
from methodlab.problems.wave1standing import Wave1Standing

def MakeProblem(problem_name, lev):
    if problem_name == "Wave1":
        return Wave1(lev)
    elif problem_name == "Wave1Standing":
        return Wave1Standing(lev)
    elif problem_name == "Exponential":
        return Exponential(lev)
    else:
        raise ValueError(f"Unknown problem name '{problem_name}'")
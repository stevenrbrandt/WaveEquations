from level import level
from problemfactory import MakeProblem

params = {
    "evolver": "RK493s_star",
    "tmax": .1,
    "print_every": 1.2,
    "order": 4,
    "problem": "Wave1Standing",
    "cf1": .1,
    "cf2": 5,
    "points": 1000,
    "xmax": 1.0,
    "xmin": -1.0
}

def converge(params):
    lev = level(params["points"])
    problem = MakeProblem(params["problem"], lev)
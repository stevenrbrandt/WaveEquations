import json
from typing import Optional


class Params:
    def __init__(self, points:int=1000, order:int=2,
                 problem:"methodlab.problem.Physics.PhysicalProblem" = None,
                 evolver:"methodlab.evolver.Evolver" = None,
                 cf1:float=0.1, cf2:float=5.0, xmax:float=1, xmin:float=0.0,
                 tmax:float=1.0, tmin:float=0.0, print_every:float=100,
                 fix_steps:Optional[int]=None, tol:float=1.0) -> None:
        self.points = points
        self.order = order
        self.problem = problem
        self.evolver = evolver
        self.cf1 = cf1
        self.cf2 = cf2
        self.xmax = xmax
        self.xmin = xmin
        self.tmax = tmax
        self.tmin = tmin
        self.tol = tol
        self.print_every = print_every
        self.fix_steps = fix_steps

    def copy(self):
        return Params(points=self.points, order=self.order,problem=self.problem,evolver=self.evolver,cf1=self.cf1,
                      cf2=self.cf2,xmax=self.xmax,xmin=self.xmin,tmax=self.tmax,tmin=self.tmin,
                      print_every=self.print_every,fix_steps=self.fix_steps,tol=self.tol)

    def map(self):
        return {
            "points":self.points,
            "order":self.order,
            "problem":str(self.problem),
            "evolver":str(self.evolver),
            "cf1":self.cf1,
            "cf2":self.cf2,
            "xmax":self.xmax,
            "xmin":self.xmin,
            "tmax":self.tmax,
            "tmin":self.tmin,
            "print_every":self.print_every,
            "fix_steps":self.fix_steps,
            "tol":self.tol
        }

    def __str__(self):
        return json.dumps(self.map(), indent=2, sort_keys=True)
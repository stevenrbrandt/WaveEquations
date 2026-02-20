from ast import Param

from scipy.optimize import minimize
from time import sleep

from methodlab.CFFinder import locate_cf
from methodlab.Params import Params
from methodlab.evolvers import *
from methodlab.problems import *

class Result:
    def __init__(self, success, message, x, fun):
        self.success = success
        self.message = message
        self.x = x
        self.fun = fun

def kd(i,j):
    if i==j:
        return 1
    else:
        return 0

def myminimize(func, args, method:str)->Result:
    f1 = func(args)
    print("start with:",args,f1)
    deltas = [.01]*len(args)
    again = True
    while again:
        again = False
        for i in range(len(deltas)):
            if abs(deltas[i]) < 1e-6:
                continue
            again = True
            args_plus_delta = [args[j] + kd(i,j)*deltas[j] for j in range(len(args))]
            f2 = func(args_plus_delta)
            print(args, f1, "--->", args_plus_delta, f2)
            if f2 >= f1:
                deltas[i] = -deltas[i]/2
                print("  new deltas:", deltas)
            else:
                args = args_plus_delta
                deltas[i] *= 1.05
                f1 = f2
                print("  update args and f1")
            #sleep(15)
    return Result(success=True,message="Best",x=args,fun=f1)

def grand_function(b):
    print("try:",b)
    params = Params(points=80,cf1=.1,cf2=2,problem=Wave1(),evolver=RK43par(b[0],b[1],b[2]),tmax=3,tol=0.2,order=4)
    print("Run locate_cf()")
    cf1, cf2 = locate_cf(params,verbose=False)
    if cf1 < 0:
        val = 1e6
    else:
        val = -cf1
    print("  -->",val)
    return val

from random import random
b0 = (1+random())/4
b1 = 1-b0
b2 = 1
result = minimize(grand_function,[b0,b1,b2],method="Nelder-Mead")
if result.success:
    print("maximum value at:", result.x)
    print("maximum value:", -result.fun)
else:
    print("maximum not found:", result.message)
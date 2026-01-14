from AB4 import AB4
from AB3 import AB3
from RK2 import RK2
from RK3 import RK3
from RK4 import RK4
from RK42 import RK42
from RK42b import RK42b
from RK43 import RK43
from RK462s import RK462s
from RK493s_star import RK493s_star
from euler import Euler

def MakeEvo(name, cf):
    if name == "RK4":
        return RK4(cf)
    elif name == "RK3":
        return RK3(cf)
    elif name == "RK2":
        return RK2(cf)
    elif name == "Euler":
        return Euler(cf)
    elif name == "AB3":
        return AB3(cf)
    elif name == "AB4":
        return AB4(cf)
    elif name == "RK42":
        return RK42(cf)
    elif name == "RK43":
        return RK43(cf)
    elif name == "RK42b":
        return RK42b(cf)
    elif name == "RK462s":
        return RK462s(cf)
    elif name == "RK493s_star":
        return RK493s_star(cf)
    else:
        raise ValueError("Unknown evofactory name")
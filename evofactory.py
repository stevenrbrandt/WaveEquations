from AB4 import AB4
from AB3 import AB3
from Bu42 import Bu42
from RK2 import RK2
from RK3 import RK3
from RK35s_star import RK35s_star
from RK23star import RK23star
from RK4 import RK4
from RK42 import RK42
from RK42b import RK42b
from RK43 import RK43
from RK462s import RK462s
from RK493s_star import RK493s_star
from RK4_18star import RK4_18star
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
    elif name == "RK3star":
        return RK23star(cf)
    elif name == "RK35s_star":
        return RK35s_star(cf)
    elif name == "RK4_18star":
        return RK4_18star(cf)
    elif name == "Bu42":
        return Bu42(cf)
    else:
        raise ValueError("Unknown evofactory name")
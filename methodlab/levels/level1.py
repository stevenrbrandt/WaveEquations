import numpy as np

from methodlab.Params import Params
from methodlab.levels.level import level, level_type


def same(a, b):
    return abs(a-b) < 1e-10

class level1(level):
    def __init__(self, params:Params)->None:
        level.__init__(self, params)
        self.data:dict[str,np.ndarray[np.float64]] = dict()
        self.n = params.points
        self.xmax = params.xmax
        self.xmin = params.xmin
        self.order = params.order
        self.ghosts = params.order//2
        self.x = np.zeros(self.n)
        for i in range(self.n):
            self.x[i] = params.xmin + i*(params.xmax-params.xmin)/(self.n)
        self.dx = (self.x[self.n-1] - self.x[0])/(self.n-1)
        assert self.dx > 0
        assert same(params.xmin + self.dx*self.n, params.xmax),\
            f"xmin={params.xmin}, xmax={params.xmax}, dx={self.dx}, n={self.n}"
        assert same(self.x[self.n-1]+self.dx, params.xmax), \
            f"xmin={params.xmin}, xmax={params.xmax}, dx={self.dx}, n={self.n}, x={self.x[self.n-1]}"
        assert self.dx > 0

    def dimensions(self )->list[int]:
        return self.n

    def mk_field(self,name:str,data:np.ndarray)->np.ndarray:
        self.data[name] = data
        return data

    def divx(self, data)->np.ndarray[np.float64]:
        if self.order == 2:
            g = self.ghosts
            result = (np.roll(data, 1) - np.roll(data, -1))/(2*self.dx)
            return result
        else:
            raise NotImplementedError

    def divx2(self, data)->np.ndarray[np.float64]:
        if self.order == 2:
            result = (np.roll(data,1) + np.roll(data,-1) - 2*data)/(self.dx**2)
            assert not np.isnan(result).any(), f"dx={self.dx}, order={self.order}"
            return result
        elif self.order == 4:
            result = (-np.roll(data,2)/12-np.roll(data,-2)/12+
                      4*np.roll(data,1)/3+4*np.roll(data,-1)/3-
                      5*data/2)/(self.dx**2)
            assert not np.isnan(result).any(), f"dx={self.dx}, order={self.order}"
            return result
        else:
            raise NotImplementedError

    def copy(self, name:str) ->level_type:
        return self.data[name].copy()

if __name__ == '__main__':
    import matplotlib.pyplot as plt
    lev = level1(100, order=2)
    k = 2*np.pi
    y = np.sin(k * lev.x)
    dy = lev.divx2(y)
    dy2 = -k**2 * y
    plt.plot(lev.x, y, label="y")
    plt.plot(lev.x, dy, label="dy")
    plt.plot(lev.x, dy2, linestyle='dashed', label="dy2")
    plt.legend()
    plt.show()

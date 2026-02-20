import numpy as np

from methodlab.Params import Params
from methodlab.utils import same


class level3:
    def __init__(self, params:Params)->None:
        self.data:dict[str,np.ndarray[np.float64]] = dict()
        self.n = params.points
        xmin = params.xmin
        xmax = params.xmax
        self.xmax = xmax
        self.xmin = xmin
        self.order = params.order
        self.ghosts = params.order//2
        n = params.points
        self.x = np.zeros((n,n,n))
        self.y = np.zeros((n,n,n))
        self.z = np.zeros((n,n,n))
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    self.x[i,j,k] = xmin + i*(xmax-xmin)/(self.n)
                    self.y[i,j,k] = xmin + j*(xmax-xmin)/(self.n)
                    self.z[i,j,k] = xmin + k*(xmax-xmin)/(self.n)
        self.dx = (self.x[n-1,0,0] - self.x[0,0,0])/(self.n-1)
        self.dy = (self.y[0,n-1,0] - self.y[0,0,0])/(self.n-1)
        self.dz = (self.z[0,0,n-1] - self.z[0,0,0])/(self.n-1)
        assert same(self.dx, self.dz)
        assert same(self.dx, self.dy)
        assert same(xmin + self.dx*n, xmax), f"{xmin} + {self.dx}*{n} != {xmax}"
        assert same(self.x[n-1,0,0]+self.dx, xmax)
        assert self.dx > 0

    def dimensions(self) -> list[int]:
        return [self.n, self.n, self.n]

    def mk_field(self,name:str,data:np.ndarray)->np.ndarray:
        self.data[name] = data
        return data

    def divx(self, data, d=0)->np.ndarray:
        dv = [self.dx, self.dy, self.dz][d]
        if self.order == 2:
            g = self.ghosts
            result = (np.roll(data, 1, axis=d) - np.roll(data, -1, axis=d))/(2*dv)
            return -result
        elif self.order == 4:
            result = (np.roll(data, -2, axis=d) - np.roll(data, 2, axis=d) \
                    -8*np.roll(data, -1, axis=d) + 8*np.roll(data, 1, axis=d))/(12*dv)
            return -result
        else:
            raise NotImplementedError

    def divx2(self, data, d=0)->np.ndarray[np.float64]:
        dv = [self.dx, self.dy, self.dz][d]
        if self.order == 2:
            result = (np.roll(data,1,axis=d) + np.roll(data,-1,axis=d) - 2*data)/(dv**2)
            return result
        elif self.order == 4:
            result = (-np.roll(data,2,axis=d)/12-np.roll(data,-2,axis=d)/12+
                      4*np.roll(data,1,axis=d)/3+4*np.roll(data,-1,axis=d)/3-
                      5*data/2)/(dv**2)
            return result
        else:
            raise NotImplementedError

    def divy2(self, data):
        return self.divx2(data, 1)

    def divz2(self, data):
        return self.divx2(data, 2)

    def divy(self, data):
        return self.divx(data, 1)

    def divz(self, data):
        return self.divx(data, 2)

    def copy(self, name:str):
        return self.data[name].copy()


# if __name__ == '__main__':
#     import matplotlib.pyplot as plt
#     lev = level(100, order=2)
#     k = 2*np.pi
#     y = np.sin(k * lev.x)
#     dy = lev.divx2(y)
#     dy2 = -k**2 * y
#     plt.plot(lev.x, y, label="y")
#     plt.plot(lev.x, dy, label="dy")
#     plt.plot(lev.x, dy2, linestyle='dashed', label="dy2")
#     plt.legend()
#     plt.show()

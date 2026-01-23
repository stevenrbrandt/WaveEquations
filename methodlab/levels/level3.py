import numpy as np
class level:
    def __init__(self, n:int, xmin:float=0.0, xmax:float=1.0, order:int=4)->None:
        self.data:dict[str,np.ndarray[np.float64]] = dict()
        self.n = n
        self.xmax = xmax
        self.xmin = xmin
        self.order = order
        self.ghosts = order//2
        self.x = np.zeros(n,n,n)
        self.y = np.zeros(n,n,n)
        self.z = np.zeros(n,n,n)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    self.x[i,j,k] = xmin + i*(xmax-xmin)/(self.n)
                    self.y[i,j,k] = xmin + j*(xmax-xmin)/(self.n)
                    self.z[i,j,k] = xmin + k*(xmax-xmin)/(self.n)
        self.dx = (self.x[n-1] - self.x[0])/(self.n-1)
        self.dy = self.dx
        self.dz = self.dx
        assert xmin + self.dx*n == xmax
        assert self.x[n-1]+self.dx == xmax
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
            return result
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

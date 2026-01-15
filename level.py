import numpy as np

def same(a, b):
    return abs(a-b) < 1e-10

class level:
    def __init__(self, n:int, xmin:float=0.0, xmax:float=1.0, order:int=4)->None:
        self.data:dict[str,np.ndarray[np.float64]] = dict()
        self.n = n
        self.xmax = xmax
        self.xmin = xmin
        self.order = order
        self.ghosts = order//2
        self.x = np.zeros(n)
        for i in range(n):
            self.x[i] = xmin + i*(xmax-xmin)/(self.n)
        self.dx = (self.x[n-1] - self.x[0])/(self.n-1)
        assert same(xmin + self.dx*n, xmax), f"xmin={xmin}, xmax={xmax}, dx={self.dx}, n={n}"
        assert same(self.x[n-1]+self.dx, xmax), f"xmin={xmin}, xmax={xmax}, dx={self.dx}, n={n}, x={self.x[n-1]}"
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
            return result
        elif self.order == 4:
            result = (-np.roll(data,2)/12-np.roll(data,-2)/12+
                      4*np.roll(data,1)/3+4*np.roll(data,-1)/3-
                      5*data/2)/(self.dx**2)
            return result
        else:
            raise NotImplementedError

if __name__ == '__main__':
    import matplotlib.pyplot as plt
    lev = level(100, order=2)
    k = 2*np.pi
    y = np.sin(k * lev.x)
    dy = lev.divx2(y)
    dy2 = -k**2 * y
    plt.plot(lev.x, y, label="y")
    plt.plot(lev.x, dy, label="dy")
    plt.plot(lev.x, dy2, linestyle='dashed', label="dy2")
    plt.legend()
    plt.show()

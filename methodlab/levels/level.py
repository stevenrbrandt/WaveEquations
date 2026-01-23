from typing import Union

import numpy as np

from methodlab.Params import Params

level_type = np.ndarray[float]

class level:
    def __init__(self, params:Params):
        pass

    def dimensions(self) -> list[int]:
        pass

    def mk_field(self, name: str, value: level_type) -> None:
        pass

    def zeros(self):
        return np.zeros(self.dimensions())

    def ones(self):
        return np.ones(self.dimensions())

    def copy(self, name: str) -> level_type:
        return self.data[name].copy()
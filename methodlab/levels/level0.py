import numpy as np

from methodlab.levels.level import level, level_type


class level0(level):
    def __init__(self):
        self.data = dict()
        self.dx = 1.0
        self.x = np.array([0.0])
        self.n = 1

    def dimensions(self) -> list[int]:
        return []

    def mk_field(self, name: str, value: level_type) -> None:
        assert type(value) == np.ndarray, f"{type(value)} is not a numpy array"
        self.data[name] = value

    def zeros(self):
        return np.array([0.0])

    def ones(self):
        return np.array([1.0])
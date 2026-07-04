import numpy as np
class EpigeneticGate:
    def __init__(self):
        self.methylation = 1.0
    def process(self, x, freq):
        self.methylation = np.clip(1.0 - freq * 0.1, 0.0, 1.0)
        return x * self.methylation
import random
class RNG:
    def __init__(self, seed=None):
        self._seed = seed
        self._rand = random.Random(seed)
    @property
    def seed(self): return self._seed
    def sample(self, population, k): return self._rand.sample(population, k)

# Dot product of a million numbers three ways, used in "Tensors and Vectorized Computation"
import operator
import random
import timeit

import numpy as np

N = 1_000_000
r = random.Random(0)
a = [r.random() for _ in range(N)]
b = [r.random() for _ in range(N)]
x, y = np.array(a), np.array(b)


def loop():
    total = 0.0
    for i in range(N):
        total += a[i] * b[i]
    return total


for name, f in [('explicit loop', loop),
                ('sum and map', lambda: sum(map(operator.mul, a, b))),
                ('NumPy', lambda: x @ y)]:
    best = min(timeit.repeat(f, number=1, repeat=15))
    print(f'{name:14s} {best * 1000:8.2f} ms')

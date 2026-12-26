"""Exact checks of the marked-edge identities on a finite cyclic group."""

from itertools import product
from math import prod

# Symmetric integer weights. No normalization is needed for these identities.
b = (12, 7, 3, 3, 7)
green = (11, 5, 3, 3, 5)
size = len(b)


def convolve(f, h):
    return [sum(f[i] * h[(z - i) % size] for i in range(size))
            for z in range(size)]


def weight(x, y):
    return b[(y - x) % size]


def cost(x, y):
    return green[(y - x) % size]


def pair_total(n, function, start_index):
    result = 0
    for m in range(start_index, n):
        for z in range(size):
            result += power[m][z] * power[n - m][z] * function[z]
    return n * result


def check(n):
    total = before = after = split = 0
    for rest in product(range(size), repeat=n - 1):
        points = (0,) + rest
        base = prod(weight(points[i - 1], points[i]) for i in range(n))
        total += base
        for i, x in enumerate(points):
            j = (i + 1) % n
            y = points[j]
            removed = base // weight(x, y)
            for w in range(size):
                targets = sum(cost(v, w) for v in points)
                before += removed * weight(x, w) * weight(w, y) * targets
                after += base * weight(y, w) * targets
            for t, v in enumerate(points):
                if t not in (i, j):
                    split += removed * weight(x, v) * weight(v, y)
    assert total == power[n][0]
    # The extra vertex in the first sum can occupy n of n+1 positions.
    assert (n + 1) * before == n * pair_total(n + 1, green, 1)
    assert after == pair_total(n, convolve(b, green), 0)
    assert split == n * sum(power[a][0] * power[n + 1 - a][0]
                            for a in range(2, n))
    print("edges", n, "before", before, "after", after, "split", split)


if __name__ == "__main__":
    power = [[1] + [0] * (size - 1)]
    for _ in range(7):
        power.append(convolve(power[-1], b))
    for n in range(2, 7):
        check(n)

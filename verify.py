"""Independent finite-state series check. Standard library only."""

from fractions import Fraction as F
from itertools import product


def solve(matrix, rhs):
    a = [list(row) + list(b) for row, b in zip(matrix, rhs)]
    m = len(a)
    for i in range(m):
        j = next(j for j in range(i, m) if a[j][i])
        a[i], a[j] = a[j], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(m):
            if j != i and a[j][i]:
                a[j] = [u - a[j][i] * v for u, v in zip(a[j], a[i])]
    return [row[m:] for row in a]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def check(points, dimension, reverse):
    """Use lattice points in the first two coordinates. Other steps die."""
    n = len(points)
    prob = F(1, 2 * dimension)
    kernel = [[prob if abs(x - z) + abs(y - w) == 1 else F(0)
               for z, w in points] for x, y in points]
    green = solve([[F(i == j) - kernel[i][j] for j in range(n)]
                   for i in range(n)], eye(n))

    # Negative one denotes a sleeper. Choose the first or last active site.
    states = [s for s in product(range(-1, n + 1), repeat=n)
              if sum(map(abs, s)) <= n]
    index = {s: i for i, s in enumerate(states)}
    matrix = eye(len(states))
    rhs = [[F(0)] * n for _ in states]
    sleep = {}
    for i, state in enumerate(states):
        active = [k for k, count in enumerate(state) if count > 0]
        if not active:
            rhs[i] = [F(count == -1) for count in state]
            continue
        x = active[-1 if reverse else 0]
        moved = list(state)
        if state[x] == 1:
            moved[x] = -1
            sleep[i] = index[tuple(moved)]
        moved[x] = state[x] - 1
        matrix[i][index[tuple(moved)]] -= 1 - sum(kernel[x])
        for y, mass in enumerate(kernel[x]):
            if mass:
                dest = moved.copy()
                dest[y] = 1 + abs(dest[y])
                matrix[i][index[tuple(dest)]] -= mass

    # At a singleton (1+lambda) f = P_jump f + lambda f_after_sleep.
    # With company there is just the jump equation, at every order.
    coeff = []
    for order in range(3):
        value = solve(matrix, rhs)
        coeff.append(value[index[(1,) * n]])
        rhs = [[F(0)] * n for _ in states]
        for i, j in sleep.items():
            rhs[i] = [u - v for u, v in zip(value[j], value[i])]
    for i in range(n):
        assert coeff[0][i] == 0
        assert coeff[1][i] == green[i][i]
        assert coeff[2][i] == -sum(g ** 3 for g in green[i]) / green[i][i]
    return coeff


if __name__ == "__main__":
    for points in [[(0, 0), (1, 0)], [(0, 0), (1, 0), (2, 0)],
                   [(0, 0), (1, 0), (1, 1), (0, 1)]]:
        for d in (2, 5):
            direct = check(points, d, False)
            assert direct == check(points, d, True)
            print("sites", len(points), "ambient dimension", d,
                  "first site coefficients", direct[1][0], direct[2][0])

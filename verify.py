"""Exact bounds from step functions:  python verify.py ac2.json ac2

f has height a[i] on the i-th of n equal cells of [-1/4, 1/4], c = a*a. Then f*f is linear between
grid points, where it equals c[k] / 2n, so its maximum is at a grid point:

    ac1, ac3   max f*f / (int f)^2 = 2n max(c) / sum(a)^2
    ac2        |f*f|_2^2 / (|f*f|_1 |f*f|_inf) = sum(u^2 + uv + v^2) / (3 sum(a)^2 max(c))

over neighbours u, v in 0, c, 0: the square of a linear piece from u to v has mean (u^2 + uv + v^2) / 3.
"""
import json
import sys
from decimal import MAX_EMAX, MIN_EMIN, Context, Decimal, Inexact, InvalidOperation


def integers(values):
    # a float is an integer over a power of two; a common factor cancels in the ratios
    pairs = [v.as_integer_ratio() for v in values]
    d = max(q for _, q in pairs)
    return [p * (d // q) for p, q in pairs]


def convolve(p, q):
    # p, q >= 0. Read as digits in base 10^w > max(c), one exact product holds every c[k]
    n = 2 * len(p) - 1
    w = len(str(len(p) * max(p) * max(q)))
    exact = Context(prec=w * (n + 1), Emax=MAX_EMAX, Emin=MIN_EMIN, traps=[Inexact, InvalidOperation])
    x, y = (Decimal("".join(str(v).zfill(w) for v in a)) for a in (p, q))
    s = str(exact.multiply(x, y)).zfill(w * n)
    return [int(s[i:i + w]) for i in range(0, w * n, w)]


def bound(values, problem):
    a = integers(values)
    n, total = len(a), sum(a)
    pos, neg = [max(v, 0) for v in a], [max(-v, 0) for v in a]
    c = convolve(pos, pos)
    if any(neg):
        assert problem == "ac3"
        c = [x - 2 * y + z for x, y, z in zip(c, convolve(pos, neg), convolve(neg, neg))]
    assert sum(c) == total ** 2 > 0
    if problem == "ac2":
        y = [0, *c, 0]
        return sum(u * u + u * v + v * v for u, v in zip(y, y[1:])), 3 * total ** 2 * max(c)
    return 2 * n * max(c), total ** 2


if __name__ == "__main__":
    path, problem = sys.argv[1:]
    assert problem in ("ac1", "ac2", "ac3")
    top, bottom = bound(json.load(open(path))["values"], problem)
    lower = problem == "ac2"
    digits = top * 10**20 // bottom if lower else -(-top * 10**20 // bottom)  # round to the safe side
    print(problem, ">=" if lower else "<=", f"{digits // 10**20}.{digits % 10**20:020d}")

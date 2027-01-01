import functools
import operator
import sys
from collections import Counter


def common(filename, n):
    with open(filename) as f:
        data = [int(x) for x in f.read().splitlines()]
    xs = Counter(data)
    data = [x[0] for x in xs.most_common()]
    return data[min(n, 0) : len(data) if n < 0 else n]


def combine(xs):
    return functools.reduce(operator.mul, xs, 1)


if __name__ == "__main__":
    print(combine(common(sys.argv[1], 3)))
    print(combine(common(sys.argv[1], -3)))

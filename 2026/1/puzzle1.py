import functools
import operator
import sys
from collections import Counter


def common(filename, n):
    with open(filename) as f:
        data = [int(x) for x in f.read().splitlines()]
    xs = Counter(data)
    data = [x[0] for x in xs.most_common(n)]
    return data


def combine(xs):
    return functools.reduce(operator.mul, xs, 1)


if __name__ == "__main__":
    print(combine(common(sys.argv[1], 3)))

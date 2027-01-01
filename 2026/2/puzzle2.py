import sys
from collections import Counter


def load(filename):
    with open(filename) as f:
        raw = f.read().strip()
    return raw


def lengthen(raw):
    freq = Counter(raw)
    output = f"""{freq["r"] * "r"}{freq["v"] * "v"}{freq["b"] * "b"}{freq["g"] * "g"}{freq["y"] * "y"}{freq["o"] * "o"}"""
    # for x, n in freq.most_common():
    #     output += x * n
    return output


def distance(raw):
    directions = [{"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}[x] for x in raw]

    pos, dist = 0, 0
    for direction in directions:
        # breakpoint()
        if direction == pos:
            dist += 6
        elif direction < pos:
            dist += direction + 6 - pos
            pos = direction
        else:
            dist += direction - pos
            pos = direction

    # breakpoint()
    return dist


if __name__ == "__main__":
    print(distance(load(sys.argv[1])))
    print(distance(lengthen(load(sys.argv[1]))))

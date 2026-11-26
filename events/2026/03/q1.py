import re
import sys
from math import sumprod


def multipliers(weights: list[int]) -> list[int]:
    return [w ** (len(weights) - i - 1) for i, w in enumerate(weights)]


grand_total = 0

with open(sys.argv[1], "r") as file:
    for line in file:
        w, v = re.match(r"ISO-(\d+) (\d+)", line).groups()  # type: ignore
        w = list(map(int, w))
        while len(w) < len(v):
            w.extend(w)
        w = w[-len(v) :]
        v = list(map(int, v))
        grand_total += sumprod(multipliers(w), v)

print(grand_total)

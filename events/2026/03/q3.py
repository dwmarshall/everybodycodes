import re
import sys
from itertools import count
from math import sumprod


def multipliers(weights: list[int]) -> list[int]:
    return [w ** (len(weights) - i - 1) for i, w in enumerate(weights)]


def least(mults: list[int], target: int) -> int:
    rev: list[int] = list(reversed(mults))
    for i in count(1):
        digits = list(reversed([int(d) for d in str(i)]))
        if sumprod(rev[: len(digits)], digits) == target:
            return i
    return -1


grand_total = 0

with open(sys.argv[1], "r") as file:
    for line in file:
        w, orig_v = re.match(r"ISO2-(\d+) (\d+)", line).groups()  # type: ignore
        v = list(map(int, orig_v))
        w = list(map(int, w))
        while len(w) < len(v):
            w.extend(w)
        w = w[-len(v) :]
        m = multipliers(w)
        votes = int(sumprod(m, v))
        if least(m, votes) == int(orig_v):
            grand_total += votes

print(grand_total)

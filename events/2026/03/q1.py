import re
import sys


def votes(weights: list[int], votes: list[int]) -> int:
    total: int = 0
    tuples: list[tuple[int, int]] = list(zip(weights, votes))
    for i, (w, v) in enumerate(tuples):
        total += w ** (len(weights) - i - 1) * v

    return total


grand_total = 0

with open(sys.argv[1], "r") as file:
    for line in file:
        w, v = re.match(r"ISO-(\d+) (\d+)", line).groups()  # type: ignore
        w = list(map(int, w))
        while len(w) < len(v):
            w.extend(w)
        w = w[-len(v) :]
        v = list(map(int, v))
        grand_total += votes(w, v)

print(grand_total)

import re
import sys
from collections import defaultdict

data: dict[int, dict[int, dict[int, int]]] = defaultdict(
    lambda: defaultdict(lambda: defaultdict(int))
)

with open(sys.argv[1], "r") as file:
    for line in file:
        id, q, p, t = map(int, re.findall(r"\d+", line))
        data[id][q][p] = t

parts: dict[int, int] = defaultdict(int)
times: dict[int, int] = defaultdict(int)

for id, quest in data.items():
    for q, p in quest.items():
        parts[id] += len(p)
        times[id] += sum(p.values())

aggregate = [(parts[id], -times[id]) for id in parts]

checksum: int = 0

for i, tup in enumerate(sorted(aggregate, reverse=True)):
    checksum += (i + 1) * -tup[1]

print(checksum)

import re
import sys
from collections import defaultdict

times: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))

with open(sys.argv[1], "r") as file:
    for line in file:
        id, q, p, t = map(int, re.findall(r"\d+", line))
        times[id][p] = t

aggregate: list[int] = [sum(x.values()) for x in times.values()]

checksum: int = 0

for i, v in enumerate(sorted(aggregate)):
    checksum += (i + 1) * v

print(checksum)

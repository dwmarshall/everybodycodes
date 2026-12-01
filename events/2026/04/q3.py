import re
import sys
from collections import Counter, defaultdict

total_points: dict[int, int] = defaultdict(int)


def assign_points(t: dict[int, list[int]], points: int) -> None:
    for i in sorted(t):
        for id in t[i]:
            total_points[id] += points
        points -= len(t[i])
        if points <= 0:
            break


def process_quest(q: dict[int, dict[int, list[int]]]) -> None:

    # Get the times for part 1
    assign_points(q[1], 50)
    # Reverse the dictionary
    part1_times: dict[int, int] = {}
    for t in q[1]:
        for id in q[1][t]:
            part1_times[id] = t
    # Add in part 2 times
    part2_times: dict[int, int] = {}
    for t in q[2]:
        for id in q[2][t]:
            if id in part1_times:
                part2_times[id] = t + part1_times[id]
    # Reverse the dictionary again
    new_times: dict[int, list[int]] = defaultdict(list)
    for id, t in part2_times.items():
        new_times[t].append(id)
    assign_points(new_times, 100)
    # Add in part 3 times
    part3_times: dict[int, int] = {}
    for t in q[3]:
        for id in q[3][t]:
            if id in part2_times:
                part3_times[id] = t + part2_times[id]
    # Reverse the times one last time
    new_times.clear()
    for id, t in part3_times.items():
        new_times[t].append(id)
    assign_points(new_times, 150)


# data is quest, part, times with a list of ids
data: dict[int, dict[int, dict[int, list[int]]]] = defaultdict(
    lambda: defaultdict(lambda: defaultdict(list))
)

with open(sys.argv[1], "r") as file:
    for line in file:
        id, q, p, t = map(int, re.findall(r"\d+", line))
        data[q][p][t].append(id)

for i in sorted(data):
    process_quest(data[i])

# Count the scores so that we can resolve ties
final_scores = Counter(total_points.values())

checksum: int = 0

place: int = 1
for i in sorted(final_scores, reverse=True):
    checksum += final_scores[i] * place * i
    place += final_scores[i]

print(f"Checksum: {checksum}")

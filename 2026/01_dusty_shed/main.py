#
# https://adventofcode.com/2026/day/1
#

from collections import Counter

m = Counter()

with open('input.txt') as input:
    for line in input:
        id = int(line.strip())
        m[id] += 1

A = sorted((cnt, id) for id, cnt in m.items())

part1 = A[-3][1] * A[-2][1] * A[-1][1]
part2 = A[0][1] * A[1][1] * A[2][1]

print(f'part 1: {part1}')
print(f'part 2: {part2}')

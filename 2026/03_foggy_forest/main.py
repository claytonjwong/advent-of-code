#
# https://adventofcode.com/2026/day/3
#

# 12:22pm - read problem statement

# 12:25pm - we know when we have a square by brute-force counting
# we can iterate through the M rows and N cols of the input grid
# if the cell is empty, continue, otherwise, count the quantity of squares
# with the current cell as the top-left corner and "expand outwards"
# by considering each of the square's lengths
#           N
#     0 1 2 3
#   0 x . x
#   1 . . .
#   2 x . x
# M 3

# 12:29pm - implementation begins

A = []
with open('example.txt') as input:
    for line in input:
        A.append(line.strip())
M, N = len(A), len(A[0])

cnt = 0
for i in range(M):
    for j in range(N):
        for k in range(1, min(M - i, N - j)):
            if A[i][j] == '#' and A[i][j + k] == '#' and A[i + k][j + k] == '#' and A[i + k][j] == '#':
                cnt += 1
print(f'cnt: {cnt}')

# 12:39pm - part1 AC in ~17 minutes

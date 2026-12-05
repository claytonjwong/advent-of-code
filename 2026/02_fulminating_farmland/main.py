#
# https://adventofcode.com/2026/day/2
#

# 7:31am - read problem statement

# 7:34am ok done in ~2 minutes

# so we can use mod and a circular array:
#
# roygbv
# 0123456
#  i  j

# then we need to calculate distances

# the naive case occurs when we do NOT "wrap around"
# roygbv
# 0123456
#  i  j
# then the distance from i to j is j - i

# the other case occurs when we do "wrap around"
# roygbv
# 0123456
# j   i N

# distance to end, ie. the "tail"
# N - 1 - i

# distance from begin, ie. the remaining "wrap around"
# j + 1

# total distance
# N - 1 - i + j + 1

# simplify by canceling out the 1s
# N - i + j

# i = 4
# j = 0
# N = 6

# N - i + j = 6 - 4 + 0 = 2

# 7:44am - ok working with examples

# 7:45am - AC for part1

# 7:48am - ok done reading part2 and it makes sense
# to simply group the same colors together
# the order is arbitrary and irrelevant

rainbow = 'roygbv'
m = {c: i for i, c in enumerate(rainbow)}
N = len(m)

def distance(input):
    dist, i, j = 0, 0, 0
    for c in input:
        i = j
        j = m[c]
        if i < j:               # 🚫 without "wrap around"
            dist += j - i
        else:                   # ✅ with "wrap around"
            dist += N - i + j
    return dist

inputs = ['roygbv', 'vbgyor', 'vvvvvv', 'gbvbgrrrbvvrggrrrrborrbgooboooooborgbbborgbrvoobrovbobbrvobvvbvbvobrbbrrvrobrvrborbbvrrgvvvgrrbvbrbvoobrbbgrvrrbbrrrrobbvbbbbvgbrvrgbrobbvrbbrrrrbrvbrbbrogbbbvrbrvbgrrrgrobrgrrvvbvrbbrobobroobovrrggorbrbobbbrgbvbrrrbrrrvgbrvbggbrbrrorbrbbbbrbbvgrobooborvrbogbrvovbgvvbbbbvbbrrbbbgvbggobrgoobbovbbrrgrvvrroobbgbvbrovbgvvbbrrovbrvrgrrbbroboobbogbrgbobvrrbbrrrrbbrvbogvobbvbgvbborvorborrrrbvrrborbbbgbbvobobobvbvgrrbbgvroogbbovvrvoooogrgrbbgbrbgggbrorbrorrbbovbvbrrbgrbrgobboobgororboorbrvrobvgbrbbvorbgbrrgbgvvrobrrrgbvrrbvogbvoobbvbobvvobgvrbbbobovrbvbgrrbbborrrrgorrrvogrrobrgvrbbobbgbgbrrrrvvggoborrbbrrgbbbrvbbbobrrbgovbgbrgrbrobvorbovbgobrvgbbvorrvobbgvbrrogggrrbggbbbrbobbvorbborrvrgbgbbgobbogbbrrvbrrbrbbogrbvoobrrbbbrorbbbgobrgobogbrgboroogrgorrbbbggbroorrbggbrrorrvbgvrbbbrobbbrbbgrbbvrrgrbbvrborobgrobrovgggrbboorrvrvrrrvoogbobbogrrrorrrbvrboorvgbbrbrboroorrggorovvvobbgorrrbbbgbrbvbrooorbbgrbvooorvbvovo']
for input in inputs:
    print(f'dist: {distance(input)}')

# 7:50am - actually I'm thinking maybe order does matter since
# we start on a red, it would be sense to go to red first, right?
# ok let's sort by 'roygbv'

# 8:35am - in hindsight, the optimal order is 'rvbgyo'

from collections import Counter

for input in ['vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv', 'gbvbgrrrbvvrggrrrrborrbgooboooooborgbbborgbrvoobrovbobbrvobvvbvbvobrbbrrvrobrvrborbbvrrgvvvgrrbvbrbvoobrbbgrvrrbbrrrrobbvbbbbvgbrvrgbrobbvrbbrrrrbrvbrbbrogbbbvrbrvbgrrrgrobrgrrvvbvrbbrobobroobovrrggorbrbobbbrgbvbrrrbrrrvgbrvbggbrbrrorbrbbbbrbbvgrobooborvrbogbrvovbgvvbbbbvbbrrbbbgvbggobrgoobbovbbrrgrvvrroobbgbvbrovbgvvbbrrovbrvrgrrbbroboobbogbrgbobvrrbbrrrrbbrvbogvobbvbgvbborvorborrrrbvrrborbbbgbbvobobobvbvgrrbbgvroogbbovvrvoooogrgrbbgbrbgggbrorbrorrbbovbvbrrbgrbrgobboobgororboorbrvrobvgbrbbvorbgbrrgbgvvrobrrrgbvrrbvogbvoobbvbobvvobgvrbbbobovrbvbgrrbbborrrrgorrrvogrrobrgvrbbobbgbgbrrrrvvggoborrbbrrgbbbrvbbbobrrbgovbgbrgrbrobvorbovbgobrvgbbvorrvobbgvbrrogggrrbggbbbrbobbvorbborrvrgbgbbgobbogbbrrvbrrbrbbogrbvoobrrbbbrorbbbgobrgobogbrgboroogrgorrbbbggbroorrbggbrrorrvbgvrbbbrobbbrbbgrbbvrrgrbbvrborobgrobrovgggrbboorrvrvrrrvoogbobbogrrrorrrbvrboorvgbbrbrboroorrggorovvvobbgorrrbbbgbrbvbrooorbbgrbvooorvbvovo']:
    A, cnt = [], Counter(input)
    order = 'rvbgyo'
    for c in order:
        A.extend(c * cnt[c])
    magic = ''.join(A)
    print(f'input: {input}')
    print(f'magic: {magic}')
    print(f'dist: {distance(magic)}')

# 7:54am - now I'm thinking it makes sense to choose the farthest away color next
# so instead of transitioning from reds to oranges, we would want to go from red
# to voilet instead since red and orange are adjacent, while red and violet
# are the fartest apart possible, the first example alludes to this:
#   The program vrvbvg could be rearranged into rvvvbg, a total distance of 33.

# 8:07am - let's dynamically choose max from what's available

# for input in ['vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv', 'gbvbgrrrbvvrggrrrrborrbgooboooooborgbbborgbrvoobrovbobbrvobvvbvbvobrbbrrvrobrvrborbbvrrgvvvgrrbvbrbvoobrbbgrvrrbbrrrrobbvbbbbvgbrvrgbrobbvrbbrrrrbrvbrbbrogbbbvrbrvbgrrrgrobrgrrvvbvrbbrobobroobovrrggorbrbobbbrgbvbrrrbrrrvgbrvbggbrbrrorbrbbbbrbbvgrobooborvrbogbrvovbgvvbbbbvbbrrbbbgvbggobrgoobbovbbrrgrvvrroobbgbvbrovbgvvbbrrovbrvrgrrbbroboobbogbrgbobvrrbbrrrrbbrvbogvobbvbgvbborvorborrrrbvrrborbbbgbbvobobobvbvgrrbbgvroogbbovvrvoooogrgrbbgbrbgggbrorbrorrbbovbvbrrbgrbrgobboobgororboorbrvrobvgbrbbvorbgbrrgbgvvrobrrrgbvrrbvogbvoobbvbobvvobgvrbbbobovrbvbgrrbbborrrrgorrrvogrrobrgvrbbobbgbgbrrrrvvggoborrbbrrgbbbrvbbbobrrbgovbgbrgrbrobvorbovbgobrvgbbvorrvobbgvbrrogggrrbggbbbrbobbvorbborrvrgbgbbgobbogbbrrvbrrbrbbogrbvoobrrbbbrorbbbgobrgobogbrgboroogrgorrbbbggbroorrbggbrrorrvbgvrbbbrobbbrbbgrbbvrrgrbbvrborobgrobrovgggrbboorrvrvrrrvoogbobbogrrrorrrbvrboorvgbbrbrboroorrggorovvvobbgorrrbbbgbrbvbrooorbbgrbvooorvbvovo']:
#     A, cnt = [], Counter(input)
#     c, have = 'r', set([c for c in rainbow])
#     while have:
#         have.remove(c)
#         A.extend(c * cnt[c])
#         dist, next = 0, '?'  # find max distance to next character
#         for it in have:
#             if dist < distance(it):
#                 dist = distance(it)
#                 next = it
#         c = next
#     magic = ''.join(A)
#     print(f'input: {input}')
#     print(f'magic: {magic}')
#     print(f'dist: {distance(magic)}')

# 8:18am - part2 AC

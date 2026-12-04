import sys
input = sys.stdin.readline

N = int(input())
points = list(map(int, input().split()))
sorted_points = sorted(set(points))
order = {}

# print(points)
# print(sorted_points)

for i, sp in enumerate(sorted_points):
    order[sp] = i

for p in points:
    print(order[p], end=' ')
import sys
import heapq

input = sys.stdin.readline
min_heap = []
heapq.heapify(min_heap)

N = int(input())
for _ in range(N):
    ops = int(input())
    if ops == 0:
        if min_heap:
            print(heapq.heappop(min_heap))
        else:
            print(0)
    else:
        heapq.heappush(min_heap, ops)
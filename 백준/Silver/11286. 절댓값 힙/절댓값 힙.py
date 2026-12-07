import sys
import heapq

input = sys.stdin.readline
N = int(input())
heap = []
heapq.heapify(heap)

for _ in range(N):
    ops = int(input())
    if ops == 0:
        if heap:
            print(heapq.heappop(heap)[1])
        else:
            print(0)
    else:
        heapq.heappush(heap, (abs(ops), ops))
    
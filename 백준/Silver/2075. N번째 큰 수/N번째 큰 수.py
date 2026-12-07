import sys
import heapq

input = sys.stdin.readline
N = int(input())
min_heap = []
heapq.heapify(min_heap)

for _ in range(N):
    m_list = list(map(int, input().split()))
    for m in m_list:
        if len(min_heap) < N:
            heapq.heappush(min_heap, m)
        else:
            if min_heap[0] < m:
                heapq.heappop(min_heap)
                heapq.heappush(min_heap, m)

print(min_heap[0])
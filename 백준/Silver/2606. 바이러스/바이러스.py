import sys
from collections import deque

def BFS(R):
    global G; global cnt; global visited
    
    dq = deque()
    visited[R] = 1
    
    for n in G[R]:
        dq.append(n)

    while dq:
        u = dq.popleft()
        if visited[u] == 0:
            cnt += 1
            visited[u] = 1
            for nv in G[u]:
                dq.append(nv)

input = sys.stdin.readline
N = int(input()); M = int(input())
G = {i: [] for i in range(1, N+1)}
cnt = 0
visited = [0] * (N+1)

for _ in range(M):
    n1, n2 = map(int, input().split())
    G[n1].append(n2); G[n2].append(n1)

BFS(1)
print(cnt)
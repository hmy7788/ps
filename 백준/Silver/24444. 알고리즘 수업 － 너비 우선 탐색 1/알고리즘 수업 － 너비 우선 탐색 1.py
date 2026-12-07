import sys
from collections import deque

def BFS(R):
    global visited
    global cnt
    global G

    dq = deque()
    dq.append(R)
    visited[R] = cnt

    for nv in G[R]:
        dq.append(nv)

    while dq:
        u = dq.popleft()
        if visited[u] == 0:
            cnt += 1
            visited[u] = cnt
            for nv in G[u]:
                dq.append(nv)
    
input = sys.stdin.readline
N, M, R = map(int, input().split())
G = {i: [] for i in range(N+1)}
visited = [0] * (N+1)
cnt = 1

for _ in range(M):
    n1, n2 = map(int, input().split())
    G[n1].append(n2); G[n2].append(n1)

for i in range(1, N+1):
    G[i].sort()

BFS(R)

print('\n'.join(map(str, visited[1:])))
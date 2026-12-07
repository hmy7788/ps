import sys
from collections import deque

def DFS(V):
    global v1; global G; global r1
    v1[V] = 1

    for u in G[V]:
        if v1[u] == 0:
            r1.append(u)
            DFS(u)

def BFS(V):
    global v2; global G; global r2
    dq = deque()
    v2[V] = 1

    for n in G[V]:
        dq.append(n)

    while dq:
        u = dq.popleft()
        if v2[u] == 0:
            r2.append(u)
            v2[u] = 1
            for n in G[u]:
                dq.append(n)

sys.setrecursionlimit(10**6)
input = sys.stdin.readline
N, M, V = map(int, input().split())
G = {i: [] for i in range(1, N+1)}
v1, v2 = [0]*(N+1), [0]*(N+1)
r1, r2 = [V], [V]

for _ in range(M):
    n1, n2 = map(int, input().split())
    G[n1].append(n2); G[n2].append(n1)

for i in range(1, N+1):
    G[i].sort()

DFS(V); BFS(V)

print(' '.join(map(str, r1)))
print(' '.join(map(str, r2)))
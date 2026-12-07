import sys
from collections import deque

def BFS(R):
    global G; global V; global cnt
    dq = deque()
    V[R] = cnt

    for nv in G[R]:
        dq.append(nv)

    while dq:
        cn = dq.popleft()
        if V[cn] == 0:
            cnt += 1
            V[cn] = cnt
            for nv in G[cn]:
                dq.append(nv)
        
input = sys.stdin.readline
N, M, R = map(int, input().split())
G = {i: [] for i in range(N+1)}
V = [0] * (N+1)
cnt = 1

for _ in range(M):
    n1, n2 = map(int, input().split())
    G[n1].append(n2); G[n2].append(n1)

for i in range(1, N+1):
    G[i].sort(reverse=True)

BFS(R)
print('\n'.join(map(str, V[1:])))
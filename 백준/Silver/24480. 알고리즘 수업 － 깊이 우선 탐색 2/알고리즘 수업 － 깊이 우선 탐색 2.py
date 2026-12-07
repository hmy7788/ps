import sys

def DFS(R):
    global cnt
    global visited
    global graph

    visited[R] = cnt
    cnt += 1

    for nv in graph[R]:
        if visited[nv] == 0:
            DFS(nv)

sys.setrecursionlimit(10**6)
input = sys.stdin.readline

N, M, R = map(int, input().split())
graph = {i: [] for i in range(N+1)}
visited = [0] * (N+1)
cnt = 1

for _ in range(M):
    n1, n2 = map(int, input().split())
    graph[n1].append(n2); graph[n2].append(n1)

for i in range(1, N+1):
    graph[i].sort(reverse=True)

DFS(R)

print('\n'.join(map(str, visited[1:])))
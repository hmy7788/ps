import sys

def DFS(comb):
    global N, M, result
    
    if len(comb) == M:
        result.append(comb[:])
        return

    for i in range(1, N+1):
        comb.append(i)
        visited[i] = 1

        DFS(comb)

        comb.pop()
        visited[i] = 0
    
sys.setrecursionlimit(10**6)
input = sys.stdin.readline
N, M = map(int, input().split())
result = []; visited = [0] * (N+1)

DFS([])

for combs in result:
    for v in combs:
        print(v, end=' ')
    print()
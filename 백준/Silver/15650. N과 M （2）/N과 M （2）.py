import sys

def DFS(current_value, comb):
    global N, M, result, visited

    if len(comb) == M:
        result.append(comb[:])
        return

    for i in range(1, N+1):
        if current_value < i:
            comb.append(i)
            visited[i] = 1
            
            DFS(i, comb)
            
            comb.pop()
            visited[i] = 0
    
sys.setrecursionlimit(10**6)
input = sys.stdin.readline
N, M = map(int, input().split())
result = []; visited = [0] * (N+1)

DFS(0, [])

for combs in result:
    for v in combs:
        print(v, end=' ')
    print()
import sys
input = sys.stdin.readline

words = []
n = int(input())

for _ in range(n):
    w = input().rstrip()
    if w not in words:
        words.append(w)

words.sort(key=lambda x: (len(x), x))

for w in words:
    print(w)
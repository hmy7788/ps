import sys
input = sys.stdin.readline

answer = []
N = int(input())

for i in range(N):
	age, name = input().split()
	age = int(age)
	answer.append([i, age, name])

answer.sort(key=lambda x: (x[1], x[0]))

for a in answer:
	print(a[1], a[2])
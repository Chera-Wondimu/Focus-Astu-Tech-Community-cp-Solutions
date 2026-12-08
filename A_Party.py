n = int(input())
parent = []
for i in range(n):
    parent.append(int(input()))
me = 0
for i in range(n):
    chera = 1
    now = i
    while parent[now] != -1:
        now = parent[now] - 1
        chera += 1
    me = max(me, chera)
print(me)

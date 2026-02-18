arr = list(map(int, input().split()))
x = int(input())

res = []
for i in arr:
    if i != x:
        res.append(i)

print(res)

a = list(map(int, input().split()))
b = list(map(int, input().split()))
res = []

for i in a:
    if i in b and i not in res:
        res.append(i)

print(res)

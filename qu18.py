arr = list(map(int, input().split()))
res = []
count = 0

for i in arr:
    if i != 0:
        res.append(i)
    else:
        count += 1

for _ in range(count):
    res.append(0)

print(res)

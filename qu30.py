arr = list(map(int, input().split()))
n = len(arr)
res = [1]*n

for i in range(n):
    for j in range(n):
        if i != j:
            res[i] *= arr[j]

print(res)

arr = list(map(int, input().split()))
n = len(arr)

for i in arr:
    count = 0
    for j in arr:
        if i == j:
            count += 1
    if count > n//2:
        print(i)
        break

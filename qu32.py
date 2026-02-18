arr = list(map(int, input().split()))
max_prod = arr[0] * arr[1]

for i in range(len(arr)):
    for j in range(i+1, len(arr)):
        if arr[i] * arr[j] > max_prod:
            max_prod = arr[i] * arr[j]

print(max_prod)

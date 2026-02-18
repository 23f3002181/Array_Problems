arr = list(map(int, input().split()))
k = int(input())
n = len(arr)
k %= n

for _ in range(k):
    first = arr[0]
    for i in range(n-1):
        arr[i] = arr[i+1]
    arr[n-1] = first

print(arr)

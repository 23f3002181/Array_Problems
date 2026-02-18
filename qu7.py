arr = list(map(int, input().split()))
k = int(input())
n = len(arr)
k = k % n

for _ in range(k):
    last = arr[n-1]
    for i in range(n-1, 0, -1):
        arr[i] = arr[i-1]
    arr[0] = last

print(arr)

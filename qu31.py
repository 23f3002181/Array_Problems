arr = list(map(int, input().split()))

total = 0
for i in arr:
    total += i

left = 0
for i in range(len(arr)):
    total -= arr[i]
    if left == total:
        print(i)
        break
    left += arr[i]

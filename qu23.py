arr = list(map(int, input().split()))

max_sum = curr = arr[0]
for i in range(1, len(arr)):
    curr = curr + arr[i] if curr + arr[i] > arr[i] else arr[i]
    max_sum = max_sum if max_sum > curr else curr

print(max_sum)

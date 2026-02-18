arr = list(map(int, input().split()))
n = len(arr) + 1

total = 0
for i in range(1, n+1):
    total += i

arr_sum = 0
for i in arr:
    arr_sum += i

print(total - arr_sum)

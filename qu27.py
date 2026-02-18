arr = list(map(int, input().split()))
n = len(arr)

for i in range(1, n+2):
    if i not in arr:
        print(i)
        break

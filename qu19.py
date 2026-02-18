arr = list(map(int, input().split()))
target = int(input())

for i in range(len(arr)):
    s = 0
    for j in range(i, len(arr)):
        s += arr[j]
        if s == target:
            print(i, j)
            exit()
print("Not found")

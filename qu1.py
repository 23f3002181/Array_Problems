arr = list(map(int, input("Enter elements: ").split()))

n = len(arr)
for i in range(n // 2):
    arr[i], arr[n - i - 1] = arr[n - i - 1], arr[i]

print("Reversed Array:", arr)

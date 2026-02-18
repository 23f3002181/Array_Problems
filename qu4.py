arr = list(map(int, input("Enter elements: ").split()))

largest = second = -10**9

for i in arr:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print("Second Largest Element:", second)

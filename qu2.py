arr = list(map(int, input("Enter elements: ").split()))

maxi = arr[0]
mini = arr[0]

for i in arr:
    if i > maxi:
        maxi = i
    if i < mini:
        mini = i

print("Maximum:", maxi)
print("Minimum:", mini)

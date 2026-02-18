a = list(map(int, input().split()))
b = list(map(int, input().split()))

if len(a) != len(b):
    print("Not Equal")
else:
    equal = True
    for i in a:
        if i not in b:
            equal = False
            break
    print("Equal" if equal else "Not Equal")

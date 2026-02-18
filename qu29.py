arr = list(map(int, input().split()))
max_len = 0

for i in arr:
    if i-1 not in arr:
        curr = i
        length = 1
        while curr+1 in arr:
            curr += 1
            length += 1
        max_len = max_len if max_len > length else length

print(max_len)

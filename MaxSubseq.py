max_count = 0
count = 1
a = int(input())
b = a + 1
if a != 0:
    while a != 0:
        if (a >= b): count += 1
        else:
            if (count > max_count): max_count = count
            count = 1
        b = a
        a = int(input())
    if (count > max_count): max_count = count
print(max_count) 

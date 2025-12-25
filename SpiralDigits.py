m, n = map(int, input().split(','))
i = 0
counter = 0
c = 1
tx = m
ty = n
bx = 0
by = 0
arr = [[0 for i in range(m)] for j in range(n)]
while c <= n*m:
    x = bx
    y = by
    
    for x in range (bx, tx):
        arr[y][x] = counter
        c += 1
        counter += 1
        if (counter == 10): counter = 0
    by += 1
    
    if c <= n*m:
        for y in range (by, ty):
            arr[y][x] = counter
            c += 1 
            counter += 1
            if (counter == 10): counter = 0
        tx -= 1
    if c <= n*m:       
        for x in range (tx - 1, bx - 1 , -1):
            arr[y][x] = counter
            c += 1
            counter += 1
            if (counter == 10): counter = 0
        ty -= 1
                
    if c <= n*m:    
        for y in range (ty - 1, by - 1, -1):
            arr[y][x] = counter
            c += 1
            counter += 1
            if (counter == 10): counter = 0
        bx += 1

for elem in arr:
    print(*elem)



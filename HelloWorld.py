if a == 0:
    if b == 0:
        if c == 0:
            print(-1)  
        else:
            print(0)  
    else:
        x = -c / b
        print(x)  
else:
    
    d = b**2 - 4*a*c
    if d >= 0:
        x1 = (-b + math.sqrt(d)) / (2*a)
        x2 = (-b - math.sqrt(d)) / (2*a)
        
        roots = []
        if x1 >= 0:
            roots.append(math.sqrt(x1))
            roots.append(-math.sqrt(x1))
        if x2 >= 0:
            roots.append(math.sqrt(x2))
            roots.append(-math.sqrt(x2))
        roots.sort()
        print(*roots)
    else:
        print(0)  

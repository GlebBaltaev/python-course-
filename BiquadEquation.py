import math
roots = []
a, b, c = map(float, input().split(","))
if a == 0:
    if b == 0:
        if c == 0:
            print(-1)  
        else:
            print(0)  
    else:
        if b * c < 0:
            x = -c/b
            roots.append(math.sqrt(x))
            roots.append(-math.sqrt(x))
            roots.sort()
            print(*roots)
        else: 
            print(0)  
    
else:
    d = b**2 - 4*a*c
    if d >= 0:
        x1 = (-b + math.sqrt(d)) / (2*a)
        x2 = (-b - math.sqrt(d)) / (2*a)

        if x1 >= 0:
            if not x1: roots.append(math.sqrt(x1))
            else:
                roots.append(math.sqrt(x1))
                roots.append(-math.sqrt(x1))
        if x1 != x2:
            if x2 >= 0:
                if x2 == 0.0: roots.append(math.sqrt(x2))
                else:
                    roots.append(math.sqrt(x2))
                    roots.append(-math.sqrt(x2))
        roots.sort()
        if roots != []:
            print(*roots)
        else: print(0)
    else:
        print(0)  

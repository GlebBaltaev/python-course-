from math import *
a = int(input())
# if (sqrt(a) == int(sqrt(a))): print("YES")
# else: print("NO")
i = 2
x = 2
flag = 0
while (x**i <= a) and (not flag):
    while (x**i <= a) and (not flag):
        if (x**i == a): 
            flag = 1
        i += 1
    x += 1
    i = 2

if flag: print("YES")
else: print("NO")
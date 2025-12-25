import math
def sum_of_three_squares(n):
    res = set()
    for i in range(1, int(math.sqrt(n)) + 1):
        for j in range(i, int(math.sqrt(n- i*i)) + 1):
            for k in range(j, int(math.sqrt(n-i*i-j*j)) + 1):
                res.add(i**2 + j**2 + k**2)
    return res
seq = set(eval(input()))

print(len(seq & sum_of_three_squares(max(seq))))

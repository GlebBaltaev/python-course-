s = input().split(',')
l = len(s)
M = []
M.append(s)
for i in range (l - 1):
   s = input().split(',') 
   M.append(s)
res = []
for i in range(l):
    l = []
    m = []
    m.append(M[i][i])
    r = []
    for j in range(i):
        l.append(M[i][j])
        r.append(M[i - j - 1][i])
    tmp = l + m + r
    res.append(tmp)
for elem in res:
    print(','.join(elem))


arr = []
for i in range (101):
    tmp = [0] * 101
    arr.append(tmp)
s = input()
while s != '':
    s = [int(x) for x in s.split(',')]
    arr[s[0]][s[1]] += 1
    s = input()
for i in range(0, 101):
    for j in range(0, 101):
        for k in range(0, arr[i][j]):
            print(str(i) + ', ' + str(j))
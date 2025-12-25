s = input()
N = []
while s != '':
    N.append([float(x) for x in s.split(',')])
    s = input()
minx = N[0][0]
maxx = N[0][0]
miny = N[0][1]
maxy = N[0][1]
minz = N[0][2]
maxz = N[0][2]
for elem in N:
    minx = min(minx, elem[0])
    maxx = max(maxx, elem[0])
    miny = min(miny, elem[1])
    maxy = max(maxy, elem[1])
    minz = min(minz, elem[2])
    maxz = max(maxz, elem[2])
print((maxx-minx)*(maxy-miny)*(maxz-minz))

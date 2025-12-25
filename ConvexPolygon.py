import math
def sort_point(points):
    x_c = 0
    y_c = 0
    for i in range(len(points)):
        x_c += points[i][0]
        y_c += points[i][1]
    x_c /= len(points)
    y_c /= len(points)
    angel = []
    for i in range(len(points)):
        angel.append(math.atan2(points[i][1] - y_c, points[i][0] - x_c))
    points_sort = [pt for _, pt in sorted(zip(angel, points))]
    return points_sort

def isvipukl(points):
    l = len(points)
    for i in range(l):
        if ((points[(i + 1) % l][0] - points[i][0]) * (points[(i + 2) % l][1] - points[i][1]) - (points[(i + 2) % l][0] - points[i][0]) * (points[(i + 1) % l][1] - points[i][1])) < 0: return False
    return True   
        
  

points = []
while cord := input():
    x, y = map(int, cord.split(","))
    points.append((x, y))
points_sort = sort_point(points)
print(isvipukl(points_sort))
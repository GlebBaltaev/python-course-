import math

galaxies = {}
while True:
    line = input()
    if ' ' not in line:
        break
    x, y, z, name = line.split()
    x, y, z = float(x), float(y), float(z)
    galaxies[(x, y, z)] = name

distances = []
for  coords1, name1 in galaxies.items():
    for coords2, name2 in galaxies.items():
        if (name2 > name1) or (name2 == name1):
            dx, dy, dz = coords1[0] - coords2[0], coords1[1] - coords2[1], coords1[2] - coords2[2]
            distance = math.sqrt(dx**2 + dy**2 + dz**2)
            distances.append((distance, name1, name2))

max_distance = max(distances)

print(max_distance[1], max_distance[2])
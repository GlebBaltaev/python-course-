kol = {}
pl = {}
while (s := input().split('/')) != ['']:
    if (s[0][0] >= '0' and s[0][0] <= '9'):
        s[0] = s[0].replace(' ', '')
        kol.setdefault(s[0], set()).add(s[1])
    else:
        s[1] = s[1].replace(' ', '')

        pl.setdefault(s[0], []).append(s[1])
for name in pl:
    kolod = set()
    for koloda in pl[name]:
        kolod |= kol[koloda]
    pl[name] = len(kolod)


max_value = max(pl.values())

max = [k for k, v in pl.items() if v == max_value]
max.sort()
for name in max:
    print(name)

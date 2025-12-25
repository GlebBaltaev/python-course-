def squares(w,h, *args):
    field = [['.' for _ in range (w)] for _ in range (h)]
    for k in range (len(args)):
        for i in range(int(args[k][2])):
            for j in range(int(args[k][2])):
                field[i + args[k][1]][j + args[k][0]] = args[k][3]
    for elem in field:
        print("".join(map(str, elem)))

def turtle(coord, direction):
    x, y = coord
    direction = -direction
    directions = [(1, 0), (0, -1), (-1, 0), (0, 1)] 
    current_direction = directions[direction]   
    while True:
        command = yield (x, y)
        if command == 'f':
            x += current_direction[0]
            y += current_direction[1]
        elif command == 'l':
            direction = (direction - 1) % 4
            current_direction = directions[direction]
        elif command == 'r':
            direction = (direction + 1) % 4
            current_direction = directions[direction]

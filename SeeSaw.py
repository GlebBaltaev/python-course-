from collections import deque

def seesaw(sequence):
    even_queue = deque()
    odd_queue = deque()
    for item in sequence:
        if item % 2 == 0:
            even_queue.append(item)
        else:
            odd_queue.append(item)
    while even_queue or odd_queue:
        if even_queue:
            yield even_queue.popleft()
        if odd_queue:
            yield odd_queue.popleft()

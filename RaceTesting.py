from itertools import *
def speed(path, stops, times):
    path_iter = iter(path)
    stops_iter = cycle(iter(stops))
    times_iter = cycle(iter(times))
    
    time = 0
    while True:
        stops = next(stops_iter)
        time = next(times_iter)
        distance = 0
        for _ in range(stops):
            try:
                d = next(path_iter)
            except:
                if (distance != 0):
                    yield distance / time
                return 
        
            distance += d
            
        yield distance / time



import random
from collections.abc import Sequence, Iterable

def rnd(a, b=None):
    match (a, b):

        case (int(), None):
            return random.randint(0, a)

        case (int(), int()):
            return random.randint(a, b)

        case (float(), int() | float()):
            return random.uniform(a, b)

        case (str(), int()):
            start = random.randint(0, len(a) - b)
            return a[start:start + b]

        case (str(), None):
            return random.choice(a.split())

        case (str(), str()):
            return random.choice(a.split(b))

        case (Sequence(), None):
            return random.choice(a)

        case (Sequence(), int()):
            return random.choices(a, k=b)

        case (Iterable(), None):
            a_list = list(a)
            return random.choice(a_list)

        case (Iterable(), int()):
            a_list = list(a) 
            return random.choices(a_list, k=b)

        case (enumerate(Iterable()), int()):
            a_list = list(a)  
            return random.choices(a_list, k=b)



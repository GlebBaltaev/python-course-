import string
class Pairs:
    __slots__ = list(string.ascii_lowercase + string.ascii_uppercase )
    def __init__(self, n):
        for i, letter in enumerate(self.__slots__):
            setattr(self, letter,  (i + n) % 53)    
    def __str__(self):
        sorted_attrs = sorted(self.__slots__, key=lambda letter: getattr(self, letter))
        return ' '.join(f"{letter}" for letter in sorted_attrs)


from fractions import Fraction
from itertools import *
class Sausage:
    def __init__(self, filling='pork!', volume=Fraction(1)):
        self.filling = filling
        self.volume = Fraction(volume)
        if self.volume < 0:
            self.volume = Fraction(0)


    def __add__(self, other):
        if isinstance(other, Sausage):
            return Sausage(self.filling, self.volume + other.volume)
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, Sausage):
            return Sausage(self.filling, self.volume - other.volume)
        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, int) and other >= 0:
            return Sausage(self.filling, self.volume * other)
        return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if isinstance(other, int) and other > 0:
            return Sausage(self.filling, self.volume / other)

    def __bool__(self):
        return self.volume != 0

    def __abs__(self):
        return self.volume

    def __str__(self):
        

        full_batons = int(self.volume)
        remainder = self.volume - full_batons
        remainder_length = int(remainder * 12) 
        if (self.volume == 0 or (not full_batons and not remainder_length)):
            return '/|\n||\n||\n||\n\|'
        res = "" 
        for i in range (5):
            if i == 0:
                if full_batons: res = '/------------\\' * full_batons
                if (remainder_length): res += '/' + ''.join(list('-' for _ in range (remainder_length))) + '|' 
                if (full_batons or remainder_length): res += '\n'
                
            elif i == 4:
                if full_batons: res += '\\------------/' * full_batons
    
                if (remainder_length): res += '\\' + ''.join(list('-' for _ in range (remainder_length))) + '|'
            else:
                if (full_batons or remainder_length):
                    
                    c = cycle('|' + (self.filling*12)[:12] + '|')
                    res += ''.join(list(c.__next__() for _ in range(full_batons * 12 + remainder_length + 2 * full_batons + (remainder_length>0))))
                    if (remainder_length) : res += '|'
                    res += '\n'
        return res



class vector:
    def __init__(self, vect):
        self.data = (vect)

    def __str__(self):
        return ':'.join(map(str, self.data))
    
    def __add__(self, other):
        if isinstance(other, vector):
            return vector([a + b for a, b in zip(self.data, other.data)])
        return vector([a + b for a, b in zip(self.data, other)])
        
    def __radd__(self, other):
        return self.__add__(other)

    def __matmul__(self, other):
        if isinstance(other, vector):
            res = [a * b for a, b in zip(self.data, other.data)]
        else: 
            res = [a * b for a, b in zip(self.data, other)]
        return sum(res)
    def __rmatmul__(self, other):
        return self.__matmul__(other)
    


class NegExt:
    def __neg__(self):
        for ind in range(1, len(self.__class__.mro())-1):
            if self.__class__.mro()[ind] != NegExt and hasattr(self.__class__.mro()[ind], '__neg__'):
                return type(self).__call__(self.__class__.mro()[ind].__neg__(self))
        try:
            return type(self).__call__(self[1:-1])
        except:
            return self.__class__(self)

        

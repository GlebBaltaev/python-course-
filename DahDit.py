class morse:
    dot = 1
    def __init__(self, par="di dit dah .",  *tail):
        self.par = par
        self.res = ""
        morse.flag = 0
        for e in par:
            if e == ' ': 
                morse.flag = 1
                break
        if morse.flag:
            self.arr = par.split(' ')
        else:
            self.arr = list(par)
        if len(self.arr) == 2: 
            self.arr.extend([self.arr[1]])
            self.arr[1] = self.arr[0]
        if len(self.arr) == 3 and morse.flag == 1:
            self.arr.extend(['.'])
        else: self.arr.extend([' '])
        if morse.flag:
            self.arr[0] += ' '
        if not len(tail): self.res = self.arr[3]
        else: 
            for elem in tail:
                self.res = elem + self.res
    def __pos__(self):
        if morse.dot or self.res =='.':
            self.res = self.arr[1] + self.res
            morse.dot = 0
        else:
            self.res = self.arr[0] + self.res
        return morse(self.par, self.res)
    
    def __neg__(self):
        if ((len(self.res) == 0) or (self.res != self.arr[3] and self.res[0] != ',') and morse.flag):
            self.res = self.arr[2] + ' ' + self.res
        else: self.res = self.arr[2] + self.res
        morse.dot = 0
        return morse(self.par, self.res)
    
    def __invert__(self):
        if morse.flag: self.res = ', ' + self.res
        else: self.res = ' ' + self.res
        morse.dot = 1 
        return morse(self.par, self.res)

    def __str__(self):
       return self.res

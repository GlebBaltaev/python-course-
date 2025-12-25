class ExceptionTree:
    def __init__(self):
        self.exceptions = {1: type("Exception1", (Exception,), {"n": 1})}

    def __call__(self, n):
        if n not in self.exceptions:
            parent = n // 2
            if parent not in self.exceptions:
                self(parent)
            self.exceptions[n] = type(f"Exception{n}", (self.exceptions[parent],), {"n": n})
        return self.exceptions[n]


etree = ExceptionTree()
excs = [etree(i) for i in (1, 2, 5, 12, 20)]
for Ethrow in excs:
    print(f"Throw {Ethrow.n}", end="")
    for Ecatch in excs:
        if Ethrow != Ecatch:
            try:
                raise Ethrow
            except Ecatch:
                print(f", {Ecatch.n} caught", end="")
            except Exception:
                print(f", {Ecatch.n} missed", end="")
    print()

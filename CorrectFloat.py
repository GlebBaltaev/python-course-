from functools import wraps


class Fix:
    def __init__(self, n):
        self.n = n

    def __call__(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            args = tuple(round(a, self.n) if isinstance(a, float) else a for a in args)
            kwargs = {k: round(v, self.n) if isinstance(v, float) else v for k, v in kwargs.items()}
            result = func(*args, **kwargs)
            if isinstance(result, float):
                return round(result, self.n)
            return result
        return wrapper

class MixedObject:
    def __init__(self):
        pass

    def __str__(self):
        fields = sorted((name, value) for name, value in self.__dict__.items())
        return ', '.join(f'{name}={value}' for name, value in fields)

def mix(*args):
    mixed = MixedObject()
    for obj in args:
 
        if hasattr(obj, '__dict__'):
            for name, value in obj.__dict__.items():
                if not callable(value) and not name.startswith('_'):
                    setattr(mixed, name, value)

        for name in dir(obj.__class__):
            if not name.startswith('_') and not callable(getattr(obj.__class__, name)):
                if not hasattr(mixed, name):
                    setattr(mixed, name, getattr(obj.__class__, name))

        if not hasattr(obj, '__dict__'):
            for name in dir(obj):
                if not name.startswith('_') and not callable(getattr(obj, name)):
                    setattr(mixed, name, getattr(obj, name))

    return mixed

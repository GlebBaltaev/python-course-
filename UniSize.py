def sizer(cls):
    class SizeDescriptor:
        def __get__(self, obj, cls):
            if obj is None:
                return self
            if 'size' in obj.__dict__:
                return obj.__dict__['size']
            if hasattr(obj, '__len__'):
                return len(obj)
            if hasattr(obj, '__abs__'):
                return abs(obj)
            return 0
        def __set__(self, obj, value):
            obj.__dict__['size'] = value
        def __delete__(self, obj):
            obj.__dict__.pop('size', None)

    cls.size = SizeDescriptor()
    return cls

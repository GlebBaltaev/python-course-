class AnnoDoc(type):
    def __new__(cls, name, bases, attrs):
        doc = attrs.get("__doc__", "")
        annotations = attrs.get("__annotations__", {})
        new_annotations = {}
        for name, value in annotations.items():
            if isinstance(value, str):
                if name in attrs: 
                    if attrs[name] is not None:
                        new_annotations[name] = type(attrs[name])
                    if doc:
                        doc += f"\n{name}: {value}"
                    else:
                        doc = f"{name}: {value}"
                else:
                    if doc:
                        doc += f"\n{name}: {value}"
                    else:
                        doc = f"{name}: {value}"
            else:
                new_annotations[name] = value
        if len(doc) == 0: doc = None
        attrs["__doc__"] = doc
        attrs["__annotations__"] = new_annotations
        return super().__new__(cls, name, bases, attrs)

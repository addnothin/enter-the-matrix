class Vector:
    """Construct a class vector, stores datas"""
    def __init__(self, data: list):
        self.data = [x for x in data]
        self.shape = (len(self.data),)
        for i in self.data:
            if not isinstance(i, (complex, float, int)):
                raise TypeError(f"{type(i)} '{i}' is not suited")

    def __len__(self):
        return len(self.data)

    def __getitem__(self, key):
        return self.data[key]

    def __str__(self):
        return "\n".join((f"[{i}]")for i in self.data)

from .error import *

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

    def add(self, vec: Vector):
        """Addition between two vector of the same shape"""
        if self.shape != vec.shape:
            raise ShapeError("Addition between two different size vector is prohibited")
        self.data = [i + j for i, j in zip(self.data, vec.data)]

    def sub(self, vec: Vector):
        """Subtraction between two vector of the same shape"""
        if self.shape != vec.shape:
            raise ShapeError("Subtraction between two different size vector is prohibited")
        self.data = [i - j for i, j in zip(self.data, vec.data)]

    def scl(self, scl: (complex | float | int)):
        """Scaling of vector by a number"""
        if not isinstance(scl, (complex | float | int)):
            raise TypeError(f"{scl} is not a number")
        self.data = [i * scl for i in self.data]

    @staticmethod
    def linear_combination(lst_vec: list[Vector], lst_scl: list):
        """Create a vector based on a linear combination between lst_vec and lst_scl"""
        if not lst_vec or not lst_scl:
            raise EmptyParameterError("Empty parameter")

        if len(lst_vec) != len(lst_scl):
            raise ShapeError("Combination of the parameters must be on the same length")

        sums = Vector([0.] * len(lst_vec[0]))
        for vec, scl in zip(lst_vec, lst_scl):
            temp = Vector(vec)
            temp.scl(scl)
            sums.add(temp)
        return sums

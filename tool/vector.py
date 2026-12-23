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


    def __add__(self, other: Vector):
        """Addition with operator between two vectors"""
        if not isinstance(other, Vector):
            return NotImplemented
        if self.shape != other.shape:
            raise ShapeError("Addition between two different size vector is prohibited")
        return Vector([i + j for i, j in zip(self.data, other.data)])


    def __sub__(self, other: Vector):
        """Subtraction with operator between two vectors"""
        if not isinstance(other, Vector):
            return NotImplemented
        if self.shape != other.shape:
            raise ShapeError("Subtraction between two different size vector is prohibited")
        return Vector([i - j for i, j in zip(self.data, other.data)])


    def __mul__(self, other: (complex | float | int)):
        """Multiplication with operator between a vector and a scalar"""
        if not isinstance(other, (complex | float | int)):
            return NotImplemented
        return Vector([i * other for i in self.data])


    def add(self, vec: Vector):
        """Addition between two vector of the same shape"""
        temp = self + vec
        self.data = temp.data


    def sub(self, vec: Vector):
        """Subtraction between two vector of the same shape"""
        temp = self - vec
        self.data = temp.data


    def scl(self, scl: (complex | float | int)):
        """Scaling of vector by a number"""
        temp = self * scl
        self.data = temp.data


    def dot(self, vec:Vector):
        """Return the dot product between vectors"""
        if self.shape != vec.shape:
            raise ShapeError("Dot product between two different size vector is prohibited")
        sums = 0
        for v1, v2 in zip(self.data, vec.data):
            sums += v1 * v2
        return sums


    def norm_1(self) -> float:
        """Return Taxicab norm, the sum of all absolute value of the vector"""
        return sum(abs(i) for i in self.data)

    def norm(self) -> float:
        """Return Euclidean norm, the root of the dot product from it self"""
        return self.dot(self) ** 0.5

    def norm_inf(self) -> float:
        """Return supremum norm, the highest absolute value of the vector"""
        return max((abs(i) for i in self.data), default=0)


    @staticmethod
    def linear_combination(lst_vec: list[Vector], lst_scl: list):
        """Create a vector based on a linear combination between lst_vec and lst_scl"""
        if not lst_vec or not lst_scl:
            raise EmptyParameterError("Empty parameter")

        if len(lst_vec) != len(lst_scl):
            raise ShapeError("Combination of the parameters must be on the same length")

        sums = Vector([0.] * len(lst_vec[0]))
        for vec, scl in zip(lst_vec, lst_scl):
            sums += vec * scl
        return sums

from .vector import Vector
from .error import ShapeError

class Matrix:
    """Construct a class matrix, stores lists of datas"""
    def __init__(self, data: list[list]):

        try:
            self.data = [[col for col in row] for row in data]
        except TypeError:
            raise ShapeError("Shape is not conformed")

        row = len(self.data)
        col = len(self.data[0]) if self.data else 0

        self.shape = (row, col)
        if not all((len(x) == col) for x in self.data):
            raise ShapeError("Shape is not conformed")

        for y in self.data:
            for x in y:
                if not isinstance(x, (complex, float, int)):
                    raise TypeError(f"Non suited type {type(x)} --> '{x}'")


    def __len__(self):
        return len(self.data)


    def __getitem__(self, key):
        return list(self.data[key])


    def __str__(self):
        return "\n".join((f"{i}")for i in self.data)


    def __add__(self, other: Matrix):
        """Addition with operator between two matrices"""
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ShapeError("Addition between two different size matrix is prohibited")
        return Matrix([[sx + mx for sx, mx in zip(sy, my)] for sy, my in zip(self.data, other.data)])

    def __sub__(self, other: Matrix):
        """Subtraction with operator between two matrices"""
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ShapeError("Subtraction between two different size matrix is prohibited")
        return Matrix([[sx - mx for sx, mx in zip(sy, my)] for sy, my in zip(self.data, other.data)])

    def __mul__(self, other: (complex | float | int)):
        """Multiplication with operator between a matrix and a scalar"""
        if not isinstance(other, (complex | float | int)):
            return NotImplemented
        return Matrix([[dx * other for dx in dy ] for dy in self.data])


    def add(self, mat: Matrix):
        """Addition between two matrices of the same shape"""
        temp = self + mat
        self.data = temp.data

    def sub(self, mat: Matrix):
        """Subtraction between two matrices of the same shape"""
        temp = self - mat
        self.data = temp.data

    def scl(self, scl: (complex | float | int)):
        """Scaling of matrix by a number"""
        temp = self * scl
        self.data = temp.data


    def mul_vec(self, vec: Vector) -> Vector:
        """Multiplication of a matrix with a vector"""
        if self.shape[1] != vec.shape[0]:
            raise ShapeError(f"The two shape do not match, mat:{self.shape}, vec:{vec.shape}")
        return Vector([vec.dot(Vector(row)) for row in self.data])

    def mul_mat(self, mat: Matrix) -> Matrix:
        """Multiplication of two matrices"""
        if self.shape[1] != mat.shape[0]:
            raise ShapeError(f"The two shapes do not match, left:{self.shape}, right:{mat.shape}")
        return Matrix([[Vector(a).dot(Vector(b)) for b in zip(*mat.data)] for a in self.data])
        # return Matrix([[Vector(self.data[a]).dot(Vector([col[b] for col in mat.data])) for b in range(mat.shape[1])] for a in range(self.shape[0])])


    def trace(self):
        """Calculate the trace of a matrix"""
        if self.shape[0] != self.shape[1]:
            raise ShapeError("Matrix must be square to output a trace")
        return sum(data[i] for i, data in enumerate(self.data))


    def transpose(self) -> Matrix:
        """Return the transposition of the matrix"""
        return Matrix(b for b in zip(*self.data))
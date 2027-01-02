from .vector import Vector
from .error import ShapeError, DeterminantError

def _issquare(mat: Matrix) -> bool:
    return mat.shape[0] == mat.shape[1]

def _find_nzero(mat: Matrix, pivot_row: int, pivot_col: int) -> int | None:
    """Search only below the current pivot row, and return a row that is non-zero"""
    nrows = mat.shape[0]
    for row in range(pivot_row, nrows):
        if mat.data[row][pivot_col] != 0:
            return row
    return None

def _row_swap(mat: Matrix, pivot_row: int, nzero_row: int):
    """Swap a matrix current pivot row with another none zero row"""
    mat.data[pivot_row], mat.data[nzero_row] = mat.data[nzero_row], mat.data[pivot_row]

def _divide_pivot(mat: Matrix, pivot_row: int, pivot_col: int):
    """Divide the whole row with the pivot"""
    denom = mat[pivot_row][pivot_col]
    ncols = mat.shape[1]
    for col in range(ncols):
        mat.data[pivot_row][col] /= denom

def _gauss_jordan_eliminate(mat: Matrix, pivot_row: int, pivot_col: int):
    """Subtract all rows (expect pivot row), with the first number of the current row in line wiht pivot_col as the denom, between the current row and the pivot row multiplied with the denom.
    R2 - denom[row][pcol] * R1"""
    nrows = mat.shape[0]
    ncols = mat.shape[1]
    for row in range(nrows):
        if row == pivot_row:
            continue
        factor = mat.data[row][pivot_col]
        for col in range(ncols):
            mat.data[row][col] = mat.data[row][col] - factor * mat.data[pivot_row][col]

def _gaussian_eliminate(mat: Matrix, pivot_row: int, pivot_col: int):
    """Perform the Gaussain elimination with all row below the current pivot row"""
    nrows = mat.shape[0]
    ncols = mat.shape[1]
    for row in range(pivot_row + 1, nrows):
        factor = mat.data[row][pivot_col] / mat.data[pivot_row][pivot_col]
        for col in range(ncols):
            mat.data[row][col] = mat.data[row][col] - factor * mat.data[pivot_row][col]

def _identity(nlen: int) -> Matrix:
    """Return an identity matrix with various range"""
    return Matrix([[1 if i == j else 0 for j in range(nlen)] for i in range(nlen)])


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


    def row_echelon(self) -> Matrix:
        """Return a matrix in a reduced row-echelon form"""
        copy = Matrix(self.data)
        nrows = self.shape[0]
        ncols = self.shape[1]
        pivot_row = 0
        for col in range(ncols):
            nzero_row = _find_nzero(copy, pivot_row, col)
            if nzero_row is None:
                continue
            _row_swap(copy, pivot_row, nzero_row)
            _divide_pivot(copy, pivot_row, col)
            _gauss_jordan_eliminate(copy, pivot_row, col)
            pivot_row += 1
        return copy


    def determinant(self):
        """Return the determinant form a square matrix by Gaussian elimination"""
        if not _issquare(self):
            raise ShapeError("Cannot compute the determinant from a non-square matrix")
        copy = Matrix(self.data)
        ncols = self.shape[1]
        pivot_row = 0
        det = 1
        for col in range(ncols):
            nzero_row = _find_nzero(copy, pivot_row, col)
            if nzero_row is None:
                return 0
            if nzero_row != pivot_row:
                _row_swap(copy, pivot_row, nzero_row)
                det *= -1
            _gaussian_eliminate(copy, pivot_row, col)
            det *= copy.data[pivot_row][col]
            pivot_row += 1
        return det


    def inverse(self) -> Matrix:
        """Return the inverse matrix form a square matrix by performing a Gauss-Jordan elimination"""
        if not self.determinant():
            raise DeterminantError("This matrix is irreversible")
        pivot_row = 0
        nlen = self.shape[0]
        copy = Matrix([l + r for l, r in zip(self.data, _identity(nlen))])
        for col in range(nlen):
            nzero_row = _find_nzero(copy, pivot_row, col)
            _row_swap(copy, pivot_row, nzero_row)
            _divide_pivot(copy, pivot_row, col)
            _gauss_jordan_eliminate(copy, pivot_row, col)
            pivot_row += 1
        return Matrix([i[nlen:] for i in copy.data])


    def rank(self) -> int:
        """Return the rank of the matrix"""
        copy = self.row_echelon()
        return sum(0 if all(i == 0 for i in j) else 1 for j in copy.data)

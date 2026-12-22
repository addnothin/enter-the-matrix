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

    def add(self, mtx: Matrix):
        """Addition between two matrices of the same shape"""
        if self.shape != mtx.shape:
            raise ShapeError("Addition between two different size matrix is prohibited")
        self.data = [[sx + mx for sx, mx in zip(sy, my)] for sy, my in zip(self.data, mtx.data)]

    def sub(self, mtx: Matrix):
        """Subtraction between two matrices of the same shape"""
        if self.shape != mtx.shape:
            raise ShapeError("Subtraction between two different size matrix is prohibited")
        self.data = [[sx - mx for sx, mx in zip(sy, my)] for sy, my in zip(self.data, mtx.data)]

    def scl(self, scl: (complex | float | int)):
        """Scaling of matrix by a number"""
        if not isinstance(scl, (complex | float | int)):
            raise TypeError(f"{scl} is not a number")
        self.data = [[dx * scl for dx in dy ] for dy in self.data]
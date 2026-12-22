from tool.matrix import Matrix
from tool.vector import Vector


def main():
    u = Vector([2., 3.])
    u.add(Vector([5., 7.]))
    print(u)  # [7.0] [10.0]

    u = Vector([2., 3.])
    u.sub(Vector([5., 7.]))
    print(u)  # [-3.0] [-4.0]

    u = Vector([2., 3.])
    u.scl(2.)
    print(u)  # [4.0] [6.0]

    m = Matrix([[1., 2.], [3., 4.]])
    m.add(Matrix([[7., 4.], [-2., 2.]]))
    print(m)  # [8.0, 6.0] [1.0, 6.0]

    m = Matrix([[1., 2.], [3., 4.]])
    m.sub(Matrix([[7., 4.], [-2., 2.]]))
    print(m)  # [-6.0, -2.0] [5.0, 2.0]

    m = Matrix([[1., 2.], [3., 4.]])
    m.scl(2.)
    print(m)  # [2.0, 4.0] [6.0, 8.0]


if __name__ == "__main__":
    main()
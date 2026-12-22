from tool.matrix import Matrix
from tool.vector import Vector


def main():
    print("Vector Addition:")
    u = Vector([2., 3.])
    u.add(Vector([5., 7.]))
    print(u)  # [7.0] [10.0]

    print("")

    print("Vector Subtraction:")
    u = Vector([2., 3.])
    u.sub(Vector([5., 7.]))
    print(u)  # [-3.0] [-4.0]

    print("")

    print("Vector Scaling:")
    u = Vector([2., 3.])
    u.scl(2.)
    print(u)  # [4.0] [6.0]

    print("")

    print("Matrix Addition:")
    m = Matrix([[1., 2.], [3., 4.]])
    m.add(Matrix([[7., 4.], [-2., 2.]]))
    print(m)  # [8.0, 6.0] [1.0, 6.0]

    print("")

    print("Matrix Subtraction:")
    m = Matrix([[1., 2.], [3., 4.]])
    m.sub(Matrix([[7., 4.], [-2., 2.]]))
    print(m)  # [-6.0, -2.0] [5.0, 2.0]

    print("")

    print("Matrix Scaling:")
    m = Matrix([[1., 2.], [3., 4.]])
    m.scl(2.)
    print(m)  # [2.0, 4.0] [6.0, 8.0]

    print("")

    print("Summing Vector and Scalar:")
    try:
        u = Vector([2., 3.])
        u.add(2)
        print(u) 
    except Exception as e:
        print(f"{type(e).__name__}: {e}")

    print("")

    print("Summing Matrices of different shape:")
    try:
        m = Matrix([[1., 2.], [3., 4.]])
        m.add(Matrix([[7., 3., 6.], [-2., 2., .2]]))
        print(m)
    except Exception as e:
        print(f"{type(e).__name__}: {e}")

    print("")

    print("Scaling Vector with a bad scalar:")
    try:
        u = Vector([2, 3])
        u.scl("toto")
        print(u)
    except Exception as e:
        print(f"{type(e).__name__}: {e}")

if __name__ == "__main__":
    main()
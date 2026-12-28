from tool.matrix import Matrix
from tool.vector import Vector


def main():
    print("Matrix x Vector:")
    u = Matrix([[1., 0.],
                [0., 1.]])
    v = Vector([4., 2.])
    print(u.mul_vec(v))  
    # [4.]
    # [2.]

    print("")

    u = Matrix([[2., 0.],
                [0., 2.]])
    v = Vector([4., 2.])
    print(u.mul_vec(v))  
    # [8.]
    # [4.]

    print("")

    u = Matrix([[2., -2.],
                [-2., 2.]])
    v = Vector([4., 2.])
    print(u.mul_vec(v))  
    # [4.]
    # [-4.]

    print("")

    print("Error: ")
    try:
        u = Matrix([[2., -2.],
                    [-2., 2.]])
        v = Vector([4., 2., 4.])
        print(u.mul_vec(v))  
    except Exception as e:
        print(f"{type(e).__name__}: {e}")

    print("")

    print("Matrix x Matrix:")
    u = Matrix([[1., 0.],
                [0., 1.]])
    v = Matrix([[1., 0.],
                [0., 1.]])
    print(u.mul_mat(v))  
    # [1., 0.]
    # [0., 1.]

    print("")

    u = Matrix([[1., 0.],
                [0., 1.]])
    v = Matrix([[2., 1.],
                [4., 2.]])
    print(u.mul_mat(v))  
    # [2., 1.]
    # [4., 2.]

    print("")

    u = Matrix([[3., -5.],
                [6., 8.]])
    v = Matrix([[2., 1.],
                [4., 2.]])
    print(u.mul_mat(v))  
    # [-14., -7.]
    # [44., 22.]

    print("")

    u = Matrix([[3., -5.],
                [6., 8.]])
    v = Matrix([[2., 1., 3.],
                [4., 2., 3.]])
    print(u.mul_mat(v))  
    # [-14., -7., -6.]
    # [44., 22., 42.]

    print("")

    print("Error: ")
    try:
        u = Matrix([[2., -2., 2.],
                    [-2., 2., 1.]])
        v = Matrix([[2., -2.],
                    [-2., 2.]])
        print(u.mul_mat(v))  
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
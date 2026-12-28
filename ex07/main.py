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


if __name__ == "__main__":
    main()
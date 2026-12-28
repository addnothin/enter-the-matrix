from tool.matrix import Matrix


def main():

    u = Matrix([[1., 0.],
                [0., 1.]])
    print(u.trace()) # 2.

    print("")

    u = Matrix([[2., -5., 0.],
                [4., 3., 7.],
                [-2., 3., 4.]])
    print(u.trace()) # 9.

    print("")

    u = Matrix([[-2., -8, 4.],
                [1., -23., 4.],
                [0., 6., 4.]])
    print(u.trace()) # -21.

    print("")

    try:
        u = Matrix([[-2., -8, 4.],
                    [1., -23., 4.],
                    [0., 6., 4.],
                    [4., 23., 14.]])
        print(u.trace())
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()

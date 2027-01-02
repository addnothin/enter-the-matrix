from tool.matrix import Matrix


def main():

    u = Matrix([[1., 0., 0.],
                [0., 1., 0.],
                [0., 0., 1.]])
    print(u.inverse())

    print("")

    u = Matrix([[2., 0., 0.],
                [0., 2., 0.],
                [0., 0., 2.]])
    print(u.inverse())

    print("")

    u = Matrix([[8., 5., -2.],
                [4., 7., 20.],
                [7., 6., 1.]])
    print(u.inverse())

    print("")

    u = Matrix([
        [8., 5., -2., 4.],
        [4., 2.5, 20., 4.],
        [8., 5., 1., 4.],
        [28., -4., 17., 1.]
    ])
    print(u.inverse())

    print("")

    try:
        u = Matrix([
            [8., 5., -2., 4.],
            [4., 7., 20., 4.],
            [7., 6., 1., 4.]
        ])
        print(u.inverse())
    except Exception as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()

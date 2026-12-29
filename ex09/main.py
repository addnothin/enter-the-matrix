from tool.matrix import Matrix


def main():

    u = Matrix([[1., 0.],
                [0., 1.]])
    print(u.transpose())

    print("")

    u = Matrix([[2., -5., 0.],
                [4., 3., 7.],
                [-2., 3., 4.]])
    print(u.transpose())

    print("")

    u = Matrix([[-2., -8.],
                [1., -23.],
                [0., 6.],
                [0., 3.]])
    print(u.transpose())

    print("")

    u = Matrix([[-2., -8., 3., 6.],
                [1., -2., 4., 4.]])
    print(u.transpose())



if __name__ == "__main__":
    main()

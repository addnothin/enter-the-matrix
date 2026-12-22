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


if __name__ == "__main__":
    main()
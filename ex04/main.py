from tool.vector import Vector


def main():

    u = Vector([0., 0., 0.])
    print(u.norm_1())   # 0.0
    print(u.norm())     # 0.0
    print(u.norm_inf()) # 0.0

    print("")

    u = Vector([1., 2., 3.])
    print(u.norm_1())   # 6.0
    print(u.norm())     # 3.74165738
    print(u.norm_inf()) # 3.0

    print("")

    u = Vector([-1., -2.])
    print(u.norm_1())   # 3.0
    print(u.norm())     # 2.236067977
    print(u.norm_inf()) # 2.0


if __name__ == "__main__":
    main()
from tool.vector import Vector


def main():

    u = Vector([0., 0.])
    v = Vector([1., 1.])
    print(u.dot(v)) # 0.0

    u = Vector([1., 1.])
    v = Vector([1., 1.])
    print(u.dot(v)) # 2.0

    u = Vector([-1., 6.])
    v = Vector([3., 2.])
    print(u.dot(v)) # 9.0

    try:
        u = Vector([-1., 6., 4., 2.])
        v = Vector([3., 2.])
        print(u.dot(v))
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
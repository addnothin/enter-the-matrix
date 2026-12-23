from tool.vector import Vector

def main():
    e1 = Vector([1., 0., 0.])
    e2 = Vector([0., 1., 0.])
    e3 = Vector([0., 0., 1.])

    v1 = Vector([1., 2., 3.])
    v2 = Vector([0., 10., -100.])

    print("Linear combination of 3 vectors and 3 scalars")
    u = Vector.linear_combination([e1, e2, e3], [10., -2., 0.5])
    print(u)

    print("")

    print("Linear combination of 2 vectors and 2 scalars")
    u = Vector.linear_combination([v1, v2], [10., -2.])
    print(u)

    print("")

    print("Linear combination of 2 vectors and 3 scalars")
    try:
        u = Vector.linear_combination([v1, v2], [10., -2., 3.])
        print(u)
    except Exception as e:
        print(f"{type(e).__name__}: {e}")

    print("")

    print("Linear combination of 0 vectors and 0 scalars")
    try:
        u = Vector.linear_combination([], [])
        print(u)
    except Exception as e:
        print(f"{type(e).__name__}: {e}")

if __name__ == "__main__":
    main()
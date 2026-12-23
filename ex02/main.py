from tool.matrix import Matrix
from tool.vector import Vector
from tool.lerp import lerp

def main():
    print(lerp(0., 1., 0.))    # 0.0
    print(lerp(0., 1., 1.))    # 1.0
    print(lerp(0., 1., 0.5))   # 0.5
    print(lerp(21., 42., 0.3)) # 27.3

    print(lerp(Vector([2., 1.]), Vector([4., 2.]), 0.3))
    # [2.6][1.3]

    print(lerp(Matrix([[2., 1.], [3., 4.]]), Matrix([[20., 10.], [30., 40.]]), 0.5))
    # [[11., 5.5]
    # [16.5, 22.]]

    u = Vector([2., 1.])
    v = Vector([4., 2.])
    lerp(u, v, 0.3)
    print(f"u:\n{u}")
    print(f"v:\n{v}")

    print(lerp(Vector([2., 2.]), Vector([4., 4.]), 2))

    try:
        print(lerp(Vector([2., 2.]), Matrix([[20., 10.], [30., 40.]]), 2))
    except Exception as e:
        print(f"{type(e).__name__}: {e}")

    try:
        print(lerp(Vector([2., 2.]), Vector([3., 3., 3.]), 1))
    except Exception as e:
        print(f"{type(e).__name__}: {e}")

if __name__ == "__main__":
    main()
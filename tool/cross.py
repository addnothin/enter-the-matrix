from .vector import Vector
from .error import ShapeError

def cross_product(v1: Vector, v2: Vector) -> Vector:
    """Calculate the cross product from two vector, and return a new perpendicular vector"""
    if len(v1) != 3:
        raise ShapeError(f"v1 must be 3-dimensional, got {len(v1)}")
    if len(v2) != 3:
        raise ShapeError(f"v2 must be 3-dimensional, got {len(v2)}")
    x1, y1, z1 = v1
    x2, y2, z2 = v2
    x = y1 * z2 - z1 * y2,
    y = z1 * x2 - x1 * z2,
    z = x1 * y2 - y1 * x2,
    return Vector([x, y, z])
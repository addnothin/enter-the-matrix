from .vector import Vector
from .error import EmptyParameterError, ShapeError


def angle_cos(v1: Vector, v2: Vector) -> float:
    """Calculate the cosinus between two vectors"""
    if not v1 or not v2:
        raise EmptyParameterError("Cannot calculate with empty vectors")
    return v1.dot(v2) / (v1.norm() * v2.norm())

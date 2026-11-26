"""Small, independently checkable helpers for the chosen example."""

from __future__ import annotations

import math
from collections.abc import Sequence


def f(x: float, y: float) -> float:
    return x * x + 2 * y * y


def gradient(x: float, y: float) -> tuple[float, float]:
    return (2 * x, 4 * y)


def directional_derivative(x: float, y: float, direction: Sequence[float]) -> float:
    norm = math.hypot(direction[0], direction[1])
    if not math.isclose(norm, 1.0, rel_tol=1e-9, abs_tol=1e-9):
        raise ValueError("direction must be a unit vector")
    gx, gy = gradient(x, y)
    return gx * direction[0] + gy * direction[1]


def verified_example() -> dict[str, object]:
    """Return the exact P=(1,1) values used by the narration and visuals."""
    p = (1.0, 1.0)
    g = gradient(*p)
    magnitude = math.hypot(*g)
    u = (g[0] / magnitude, g[1] / magnitude)
    return {
        "point": p,
        "height": f(*p),
        "gradient": g,
        "magnitude": magnitude,
        "unit_direction": u,
        "maximum_directional_derivative": directional_derivative(*p, u),
        "contour_value": f(*p),
    }

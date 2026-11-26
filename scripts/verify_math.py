"""Reproduce the independent derivative and numerical checks."""

from math import hypot, isclose, sqrt


def f(x: float, y: float) -> float:
    return x * x + 2 * y * y


def main() -> None:
    h = 1e-6
    for x, y in ((0.0, 0.0), (1.0, 1.0), (-0.5, 0.75), (1.4, -0.3)):
        dx = (f(x + h, y) - f(x - h, y)) / (2 * h)
        dy = (f(x, y + h) - f(x, y - h)) / (2 * h)
        assert isclose(dx, 2 * x, rel_tol=1e-7, abs_tol=1e-7)
        assert isclose(dy, 4 * y, rel_tol=1e-7, abs_tol=1e-7)

    p = (1.0, 1.0)
    assert f(*p) == 3.0
    grad = (2 * p[0], 4 * p[1])
    magnitude = hypot(*grad)
    unit = (grad[0] / magnitude, grad[1] / magnitude)
    assert grad == (2.0, 4.0)
    assert isclose(magnitude, 2 * sqrt(5), rel_tol=1e-12)
    assert isclose(hypot(*unit), 1.0, rel_tol=1e-12)
    assert isclose(grad[0] * unit[0] + grad[1] * unit[1], 2 * sqrt(5), rel_tol=1e-12)
    assert grad[0] * 2 + grad[1] * -1 == 0
    print("Verified: derivatives, P=(1,1), gradient, magnitude, unit direction, maximum rate, and contour tangent.")


if __name__ == "__main__":
    main()

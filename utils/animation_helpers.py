"""Reusable geometry for surfaces, slices, vectors, and contours."""

import numpy as np
from manim import (
    Arrow3D, Dot3D, Line, ParametricFunction, Surface, VMobject, VGroup,
    always_redraw,
)

from .colors import BLUE, CYAN, LIGHT_BLUE, WHITE
from .math_helpers import f


def bowl_surface(axes, resolution=(36, 36), domain=2.5, opacity=0.48):
    surface = Surface(
        lambda x, y: axes.c2p(x, y, f(x, y)),
        u_range=(-domain, domain),
        v_range=(-domain, domain),
        resolution=resolution,
    )
    return surface.set_fill(BLUE, opacity=opacity).set_stroke(
        color=LIGHT_BLUE, width=0.5, opacity=0.52
    )


def coordinate_grid(axes, domain=2.2, count=9, lift=0.0, color=LIGHT_BLUE,
                    stroke_width=1.0, opacity=0.55, samples=45):
    """Return matched x/y grid curves, flat at lift=0 and lifted onto z=f(x,y)."""
    lines = VGroup()
    levels = np.linspace(-domain, domain, count)
    values = np.linspace(-domain, domain, samples)
    for fixed in levels:
        for fixed_axis in ("x", "y"):
            points = []
            for value in values:
                x, y = (fixed, value) if fixed_axis == "x" else (value, fixed)
                points.append(axes.c2p(x, y, lift * f(x, y)))
            curve = VMobject()
            curve.set_points_smoothly(points)
            curve.set_stroke(color=color, width=stroke_width, opacity=opacity)
            lines.add(curve)
    return lines


def vertical_slice_plane(axes, fixed_axis="y", value=1.0,
                         variable_range=(-2.0, 2.0), height_range=(0.0, 9.0),
                         color=CYAN, opacity=0.16):
    """A translucent vertical plane through a coordinate slice of the surface."""
    if fixed_axis == "y":
        return Surface(
            lambda x, z: axes.c2p(x, value, z),
            u_range=variable_range, v_range=height_range,
            resolution=(14, 16),
        ).set_fill(color, opacity=opacity).set_stroke(color, width=0.35, opacity=0.22)
    if fixed_axis == "x":
        return Surface(
            lambda y, z: axes.c2p(value, y, z),
            u_range=variable_range, v_range=height_range,
            resolution=(14, 16),
        ).set_fill(color, opacity=opacity).set_stroke(color, width=0.35, opacity=0.22)
    raise ValueError("fixed_axis must be 'x' or 'y'")


def cross_section(axes, fixed_axis="y", value=1.0, variable_range=(-2.0, 2.0),
                  color=CYAN, stroke_width=5.0):
    """The surface curve created by holding one input fixed."""
    if fixed_axis == "y":
        point = lambda q: axes.c2p(q, value, f(q, value))
    elif fixed_axis == "x":
        point = lambda q: axes.c2p(value, q, f(value, q))
    else:
        raise ValueError("fixed_axis must be 'x' or 'y'")
    return ParametricFunction(
        point, t_range=variable_range, color=color, stroke_width=stroke_width
    )


def moving_surface_point(axes, coordinates, color=WHITE, radius=0.075):
    """A dot whose callable returns its current (x,y,z) surface coordinates."""
    return always_redraw(
        lambda: Dot3D(axes.c2p(*coordinates()), radius=radius, color=color)
    )


def secant_line(axes, start_coordinates, end_coordinates, color=WHITE,
                stroke_width=3.2):
    """A live secant between two moving points on a 3D curve."""
    return always_redraw(
        lambda: Line(axes.c2p(*start_coordinates()), axes.c2p(*end_coordinates()),
                     color=color, stroke_width=stroke_width)
    )


def rise_run_triangle(axes, start_coordinates, corner_coordinates, end_coordinates,
                      run_color=CYAN, rise_color=LIGHT_BLUE, stroke_width=3.0):
    """Two live legs of the secant's coordinate rise/run construction."""
    run = always_redraw(
        lambda: Line(axes.c2p(*start_coordinates()), axes.c2p(*corner_coordinates()),
                     color=run_color, stroke_width=stroke_width)
    )
    rise = always_redraw(
        lambda: Line(axes.c2p(*corner_coordinates()), axes.c2p(*end_coordinates()),
                     color=rise_color, stroke_width=stroke_width)
    )
    return VGroup(run, rise)


def tangent_segment(axes, start_coordinates, end_coordinates, color=WHITE,
                    stroke_width=3.0, opacity=0.7):
    """A static tangent segment described by its exact endpoint coordinates."""
    return Line(axes.c2p(*start_coordinates), axes.c2p(*end_coordinates),
                color=color, stroke_width=stroke_width).set_opacity(opacity)


def contour_curve(axes, level, color=BLUE, stroke_width=2.2, samples=160):
    """The ellipse x² + 2y² = level on an axes object."""
    return ParametricFunction(
        lambda t: axes.c2p(np.sqrt(level) * np.cos(t),
                           np.sqrt(level / 2) * np.sin(t)),
        t_range=(0, 2 * np.pi), color=color, stroke_width=stroke_width,
        use_smoothing=True,
    )


def surface_trace(axes, start, direction, distance=0.65, color=LIGHT_BLUE):
    x0, y0 = start
    dx, dy = direction
    return ParametricFunction(
        lambda t: axes.c2p(x0 + distance * dx * t, y0 + distance * dy * t,
                           f(x0 + distance * dx * t, y0 + distance * dy * t)),
        t_range=(0, 1),
        color=color,
        stroke_width=4,
    )


def xy_arrow(axes, start, delta, color, thickness=0.018):
    x, y = start
    dx, dy = delta
    return Arrow3D(
        start=axes.c2p(x, y, 0.05),
        end=axes.c2p(x + dx, y + dy, 0.05),
        color=color,
        thickness=thickness,
        height=0.16,
        base_radius=0.035,
    )

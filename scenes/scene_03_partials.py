"""Scene 3: partial derivatives as cross-sections, secants, and tangents."""

from manim import *

from utils.animation_helpers import (
    bowl_surface, cross_section, moving_surface_point, rise_run_triangle,
    secant_line, tangent_segment, vertical_slice_plane,
)
from utils.colors import BACKGROUND, CYAN, LIGHT_BLUE, MUTED, WHITE
from utils.math_helpers import f
from utils.styling import body, caption, formula


class PartialDerivativesScene(ThreeDScene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        axes = ThreeDAxes(
            x_range=(-2.2, 2.2, 1), y_range=(-2.2, 2.2, 1), z_range=(0, 10, 2),
            x_length=7.1, y_length=7.1, z_length=3.9,
            axis_config={"color": MUTED, "stroke_width": 1.0, "include_tip": True},
        )
        surface = bowl_surface(axes, resolution=(34, 34), domain=1.9, opacity=0.18)
        self.set_camera_orientation(phi=67 * DEGREES, theta=-44 * DEGREES, zoom=0.9)
        self.play(Create(axes), FadeIn(surface), run_time=2.8)
        p = Dot3D(axes.c2p(1, 1, 3), radius=0.095, color=WHITE)
        self.play(FadeIn(p, scale=0.65), run_time=0.6)

        # X section: hold y=1, move in x, and tighten a secant to its tangent.
        x_plane = vertical_slice_plane(axes, "y", 1, (-1.8, 2.0), (0, 8), CYAN, 0.18)
        x_curve = cross_section(axes, "y", 1, (-1.8, 2.0), CYAN, 5.2)
        self.play(FadeIn(x_plane), Create(x_curve), run_time=1.7)

        x_header = formula(r"y=1:\quad f(x,1)=x^2+2", "Hold y = 1:  f(x, 1) = x² + 2",
                           30, CYAN).to_corner(UL, buff=0.34)
        self.add_fixed_in_frame_mobjects(x_header)
        self.play(FadeIn(x_header), run_time=0.6)
        self.move_camera(phi=76 * DEGREES, theta=-90 * DEGREES, zoom=0.99, run_time=2.1)

        x_scan = ValueTracker(-1.5)
        x_scan_dot = moving_surface_point(
            axes, lambda: (x_scan.get_value(), 1, f(x_scan.get_value(), 1)), WHITE, 0.075
        )
        self.add(x_scan_dot)
        self.play(x_scan.animate.set_value(1.8), run_time=2.9, rate_func=smooth)
        self.remove(x_scan_dot)

        x_h = ValueTracker(0.9)
        qx = lambda: 1 + x_h.get_value()
        secant_x = secant_line(axes, lambda: (1, 1, 3),
                               lambda: (qx(), 1, f(qx(), 1)), WHITE, 3.5)
        triangle_x = rise_run_triangle(
            axes, lambda: (1, 1, 3), lambda: (qx(), 1, 3),
            lambda: (qx(), 1, f(qx(), 1)), CYAN, LIGHT_BLUE, 3.2,
        )
        tangent_x = tangent_segment(axes, (0.34, 1, 1.68), (1.66, 1, 4.32),
                                    WHITE, 2.6, 0.56)
        self.add(secant_x, triangle_x)
        self.play(Create(tangent_x), run_time=0.7)
        self.play(x_h.animate.set_value(0.12), run_time=4.0, rate_func=smooth)
        slope_x = formula(
            r"\frac{\Delta z}{\Delta x}\to\frac{\partial f}{\partial x}=2x=2",
            "rise / run → ∂f/∂x = 2x = 2", 28, WHITE,
        ).to_corner(UR, buff=0.34)
        self.add_fixed_in_frame_mobjects(slope_x)
        self.play(FadeIn(slope_x), run_time=0.65)
        triangle_label_x = body("small rise   /   small run", 19, LIGHT_BLUE).to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(triangle_label_x)
        self.play(FadeIn(triangle_label_x), run_time=0.5)
        self.wait(2.4)

        # Rotate the actual slice plane: now x is fixed while y changes.
        y_plane = vertical_slice_plane(axes, "x", 1, (-1.8, 2.0), (0, 8), LIGHT_BLUE, 0.18)
        y_curve = cross_section(axes, "x", 1, (-1.8, 2.0), LIGHT_BLUE, 5.2)
        self.play(
            FadeOut(x_plane), FadeOut(x_curve), FadeOut(tangent_x),
            FadeOut(secant_x), FadeOut(triangle_x),
            FadeOut(x_header), FadeOut(slope_x), FadeOut(triangle_label_x),
            FadeIn(y_plane), Create(y_curve), run_time=1.65,
        )

        y_header = formula(r"x=1:\quad f(1,y)=1+2y^2", "Hold x = 1:  f(1, y) = 1 + 2y²",
                           30, LIGHT_BLUE).to_corner(UL, buff=0.34)
        self.add_fixed_in_frame_mobjects(y_header)
        self.play(FadeIn(y_header), run_time=0.55)
        self.move_camera(phi=76 * DEGREES, theta=0, zoom=0.99, run_time=2.1)
        y_scan = ValueTracker(-1.5)
        y_scan_dot = moving_surface_point(
            axes, lambda: (1, y_scan.get_value(), f(1, y_scan.get_value())), WHITE, 0.075
        )
        self.add(y_scan_dot)
        self.play(y_scan.animate.set_value(1.8), run_time=2.9, rate_func=smooth)
        self.remove(y_scan_dot)
        y_h = ValueTracker(0.76)
        qy = lambda: 1 + y_h.get_value()
        secant_y = secant_line(axes, lambda: (1, 1, 3),
                               lambda: (1, qy(), f(1, qy())), WHITE, 3.5)
        triangle_y = rise_run_triangle(
            axes, lambda: (1, 1, 3), lambda: (1, qy(), 3),
            lambda: (1, qy(), f(1, qy())), CYAN, LIGHT_BLUE, 3.2,
        )
        tangent_y = tangent_segment(axes, (1, 0.45, 0.8), (1, 1.55, 5.2),
                                    WHITE, 2.6, 0.56)
        self.add(secant_y, triangle_y)
        self.play(Create(tangent_y), run_time=0.65)
        self.play(y_h.animate.set_value(0.12), run_time=4.0, rate_func=smooth)
        slope_y = formula(
            r"\frac{\Delta z}{\Delta y}\to\frac{\partial f}{\partial y}=4y=4",
            "rise / run → ∂f/∂y = 4y = 4", 28, WHITE,
        ).to_corner(UR, buff=0.34)
        self.add_fixed_in_frame_mobjects(slope_y)
        self.play(FadeIn(slope_y), run_time=0.65)
        self.wait(2.4)

        # Change the composition completely for an immediate visual comparison.
        old_objects = [axes, surface, p, y_plane, y_curve, tangent_y,
                       secant_y, triangle_y, y_header, slope_y]
        self.play(*[FadeOut(mob) for mob in old_objects], run_time=1.1)
        self.move_camera(phi=0.01 * DEGREES, theta=-90 * DEGREES, zoom=1.0, run_time=1.1)
        left_axes = Axes(
            x_range=(-1.2, 1.9, 1), y_range=(0, 6, 2),
            x_length=4.9, y_length=3.55,
            axis_config={"color": MUTED, "stroke_width": 1.1, "include_tip": True},
            tips=True,
        ).move_to(LEFT * 3.25 + DOWN * 0.05)
        right_axes = Axes(
            x_range=(-1.2, 1.9, 1), y_range=(0, 6, 2),
            x_length=4.9, y_length=3.55,
            axis_config={"color": MUTED, "stroke_width": 1.1, "include_tip": True},
            tips=True,
        ).move_to(RIGHT * 3.25 + DOWN * 0.05)
        left_curve = left_axes.plot(lambda x: x * x + 2, x_range=(-1.2, 1.55),
                                    color=CYAN, stroke_width=4.2)
        right_curve = right_axes.plot(lambda y: 1 + 2 * y * y, x_range=(-1.2, 1.48),
                                      color=LIGHT_BLUE, stroke_width=4.2)
        left_title = formula(r"y=1:\quad z=x^2+2", "y = 1:  z = x² + 2", 27, CYAN)
        right_title = formula(r"x=1:\quad z=1+2y^2", "x = 1:  z = 1 + 2y²", 27,
                              LIGHT_BLUE)
        left_title.to_edge(UP, buff=0.36).shift(LEFT * 3.25)
        right_title.to_edge(UP, buff=0.36).shift(RIGHT * 3.25)
        self.play(Create(left_axes), Create(right_axes), run_time=0.9)
        self.play(Create(left_curve), Create(right_curve), run_time=1.8)
        self.play(FadeIn(left_title), FadeIn(right_title), run_time=0.6)

        left_p = Dot(left_axes.c2p(1, 3), radius=0.07, color=WHITE)
        right_p = Dot(right_axes.c2p(1, 3), radius=0.07, color=WHITE)
        self.play(FadeIn(left_p), FadeIn(right_p), run_time=0.5)
        hx = ValueTracker(0.8)
        hy = ValueTracker(0.8)
        left_secant = secant_line(
            left_axes, lambda: (1, 3),
            lambda: (1 + hx.get_value(), f(1 + hx.get_value(), 1)), WHITE, 2.3,
        )
        right_secant = secant_line(
            right_axes, lambda: (1, 3),
            lambda: (1 + hy.get_value(), f(1, 1 + hy.get_value())), WHITE, 2.3,
        )
        self.add(left_secant, right_secant)
        self.play(hx.animate.set_value(0.06), hy.animate.set_value(0.06),
                  run_time=4.0, rate_func=smooth)
        left_tangent = Line(left_axes.c2p(0.35, 1.7), left_axes.c2p(1.65, 4.3),
                            color=WHITE, stroke_width=2.5).set_opacity(0.8)
        right_tangent = Line(right_axes.c2p(0.35, 0.4), right_axes.c2p(1.65, 5.6),
                             color=WHITE, stroke_width=2.5).set_opacity(0.8)
        self.play(Create(left_tangent), Create(right_tangent), run_time=0.8)
        compare_x = formula(r"\partial_x f(P)=2", "x slope = 2", 30, CYAN)
        compare_y = formula(r"\partial_y f(P)=4", "y slope = 4", 30, LIGHT_BLUE)
        compare_x.next_to(left_axes, DOWN, buff=0.32)
        compare_y.next_to(right_axes, DOWN, buff=0.32)
        self.play(FadeIn(compare_x), FadeIn(compare_y), run_time=0.6)
        comparison = body("At this point, the surface rises twice as fast in y.", 24, WHITE)
        comparison.to_edge(DOWN, buff=0.3)
        self.add_fixed_in_frame_mobjects(comparison)
        self.play(FadeIn(comparison), run_time=0.7)
        self.wait(5.4)

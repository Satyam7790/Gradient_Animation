"""Scene 6: reconnect the surface, coordinate rates, and contour geometry."""

from manim import *

from utils.animation_helpers import (
    bowl_surface, contour_curve, coordinate_grid, surface_trace, xy_arrow,
)
from utils.colors import AMBER, BACKGROUND, BLUE, CYAN, LIGHT_BLUE, MUTED, WHITE
from utils.math_helpers import f
from utils.styling import body, caption, formula, live_decimal, title


class ConclusionScene(ThreeDScene):
    def construct(self):
        self.camera.background_color = BACKGROUND

        # Left: a large return to the landscape with the coordinate directions visible.
        axes = ThreeDAxes(
            x_range=(-2.3, 2.3, 1), y_range=(-2.3, 2.3, 1), z_range=(0, 14, 2),
            x_length=6.4, y_length=6.0, z_length=3.6,
            axis_config={"color": MUTED, "stroke_width": 0.9, "include_tip": True},
        ).shift(LEFT * 2.15 + IN * 0.9)
        surface = bowl_surface(axes, resolution=(34, 34), domain=2.0, opacity=0.3)
        grid = coordinate_grid(axes, domain=1.9, count=7, lift=1,
                               stroke_width=0.72, opacity=0.52)
        self.set_camera_orientation(phi=66 * DEGREES, theta=-44 * DEGREES, zoom=0.96)
        self.play(Create(axes), FadeIn(surface), Create(grid), run_time=3.3)
        self.move_camera(phi=60 * DEGREES, theta=-24 * DEGREES, zoom=0.98, run_time=3.0)

        p = (1, 1)
        point = Dot3D(axes.c2p(1, 1, 3), radius=0.09, color=WHITE)
        x_direction = xy_arrow(axes, p, (0.42, 0), CYAN, thickness=0.033)
        y_direction = xy_arrow(axes, p, (0, 0.42), LIGHT_BLUE, thickness=0.033)
        gradient = xy_arrow(axes, p, (0.46, 0.92), AMBER, thickness=0.052)
        lifted = surface_trace(axes, p, (1 / np.sqrt(5), 2 / np.sqrt(5)),
                               distance=0.7, color=CYAN)
        self.play(FadeIn(point), Create(x_direction), Create(y_direction), run_time=1.1)
        self.play(Create(gradient), Create(lifted), run_time=1.1)

        x_route = surface_trace(axes, p, (1, 0), distance=0.58, color=CYAN)
        y_route = surface_trace(axes, p, (0, 1), distance=0.58, color=LIGHT_BLUE)
        x_rate = formula(r"\partial_x f(P)=2", "x-direction rate = 2", 24, CYAN)
        y_rate = formula(r"\partial_y f(P)=4", "y-direction rate = 4", 24, LIGHT_BLUE)
        x_rate.to_edge(LEFT, buff=0.35).shift(DOWN * 0.8)
        y_rate.to_edge(LEFT, buff=0.35).shift(DOWN * 1.35)
        self.add_fixed_in_frame_mobjects(x_rate, y_rate)
        x_dot = Dot3D(axes.c2p(1, 1, 3), radius=0.075, color=WHITE)
        self.play(Create(x_route), FadeIn(x_dot), FadeIn(x_rate), run_time=0.55)
        self.play(MoveAlongPath(x_dot, x_route), run_time=1.9, rate_func=smooth)
        self.wait(0.35)
        self.play(FadeOut(x_route), FadeOut(x_dot), FadeOut(x_rate), run_time=0.35)
        y_dot = Dot3D(axes.c2p(1, 1, 3), radius=0.075, color=WHITE)
        self.play(Create(y_route), FadeIn(y_dot), FadeIn(y_rate), run_time=0.55)
        self.play(MoveAlongPath(y_dot, y_route), run_time=1.9, rate_func=smooth)
        self.wait(0.35)
        self.play(FadeOut(y_route), FadeOut(y_dot), FadeOut(y_rate), run_time=0.35)

        # Right: a compact contour inset mirrors the direction on the surface.
        map_axes = Axes(
            x_range=(-2.2, 2.2, 1), y_range=(-2.0, 2.0, 1),
            x_length=4.2, y_length=2.9,
            axis_config={"color": MUTED, "stroke_width": 1.0, "include_tip": True},
            tips=True,
        ).move_to(RIGHT * 3.65 + DOWN * 0.15)
        map_contours = VGroup(
            contour_curve(map_axes, 1.5, color=BLUE, stroke_width=1.8),
            contour_curve(map_axes, 3.0, color=CYAN, stroke_width=3.5),
            contour_curve(map_axes, 5.0, color=BLUE, stroke_width=1.8),
        )
        map_point = Dot(map_axes.c2p(1, 1), radius=0.07, color=WHITE)
        map_gradient = Arrow(map_axes.c2p(1, 1), map_axes.c2p(1.37, 1.74),
                             color=AMBER, buff=0, stroke_width=4.5,
                             max_tip_length_to_length_ratio=0.18)
        map_tangent = Arrow(map_axes.c2p(1, 1), map_axes.c2p(1.27, 0.865),
                            color=LIGHT_BLUE, buff=0, stroke_width=3.2,
                            max_tip_length_to_length_ratio=0.22)
        n = np.array([1 / np.sqrt(5), 2 / np.sqrt(5)])
        tau = np.array([2 / np.sqrt(5), -1 / np.sqrt(5)])
        tick = 0.13
        right_angle = VMobject(color=WHITE, stroke_width=1.8)
        right_angle.set_points_as_corners([
            map_axes.c2p(*(np.array([1, 1]) + tick * n)),
            map_axes.c2p(*(np.array([1, 1]) + tick * (n + tau))),
            map_axes.c2p(*(np.array([1, 1]) + tick * tau)),
        ])
        map_title = caption("LEVEL MAP   •   f(x,y)=3 in cyan", 18)
        map_title.set_color(LIGHT_BLUE)
        map_title.move_to(RIGHT * 4.4 + UP * 1.95)
        perpendicular = formula(r"(2,4)\cdot(2,-1)=0", "(2, 4) · (2, −1) = 0",
                                24, AMBER)
        perpendicular.move_to(RIGHT * 3.65 + DOWN * 1.93)
        self.add_fixed_in_frame_mobjects(map_axes, map_contours, map_point,
                                         map_gradient, map_tangent, right_angle,
                                         map_title, perpendicular)
        self.play(Create(map_axes), Create(map_contours), FadeIn(map_point),
                  Create(map_gradient), Create(map_tangent), Create(right_angle),
                  FadeIn(map_title), FadeIn(perpendicular), run_time=2.0)

        heading = title("THE GRADIENT", 38, WHITE).to_corner(UL, buff=0.3)
        grad_rule = formula(r"\nabla f(x,y)=(2x,4y)", "∇f(x, y) = (2x, 4y)",
                            30, LIGHT_BLUE).to_corner(UR, buff=0.35)
        at_point = formula(r"P=(1,1):\quad\nabla f=(2,4)",
                           "P = (1, 1):  ∇f = (2, 4)", 29, WHITE)
        at_point.next_to(grad_rule, DOWN, aligned_edge=RIGHT, buff=0.12)
        unit_rule = formula(r"\widehat{\mathbf u}_{\nabla}=(1/\sqrt5,2/\sqrt5)",
                            "u∇ = (1/√5, 2/√5)", 26, WHITE)
        unit_rule.next_to(at_point, DOWN, aligned_edge=RIGHT, buff=0.1)
        self.add_fixed_in_frame_mobjects(heading, grad_rule, at_point, unit_rule)
        self.play(FadeIn(heading), FadeIn(grad_rule), run_time=0.8)
        self.wait(0.35)
        self.play(FadeIn(at_point), run_time=0.55)
        self.wait(0.3)
        self.play(FadeIn(unit_rule), run_time=0.55)
        self.wait(0.8)

        # Keep both dots synchronized: a step across the ellipse is a step uphill.
        t = ValueTracker(0)
        surface_dot = always_redraw(
            lambda: Dot3D(
                axes.c2p(1 + 0.62 * t.get_value() / np.sqrt(5),
                         1 + 1.24 * t.get_value() / np.sqrt(5),
                         f(1 + 0.62 * t.get_value() / np.sqrt(5),
                           1 + 1.24 * t.get_value() / np.sqrt(5))),
                radius=0.09, color=WHITE,
            )
        )
        contour_dot = always_redraw(
            lambda: Dot(map_axes.c2p(1 + 0.62 * t.get_value() / np.sqrt(5),
                                     1 + 1.24 * t.get_value() / np.sqrt(5)),
                        radius=0.075, color=AMBER)
        )
        height_label = caption("height f(x,y)", 19)
        height_number = live_decimal(
            lambda: f(1 + 0.62 * t.get_value() / np.sqrt(5),
                      1 + 1.24 * t.get_value() / np.sqrt(5)),
            places=2, font_size=28, color=AMBER,
        )
        height_number.next_to(height_label, RIGHT, buff=0.15)
        height_group = VGroup(height_label, height_number)
        height_group.move_to(LEFT * 5.45 + DOWN * 2.55)
        self.add_fixed_in_frame_mobjects(height_group, contour_dot)
        self.add(surface_dot)
        self.play(FadeIn(surface_dot), FadeIn(height_label), FadeIn(height_number),
                  run_time=0.8)
        self.play(t.animate.set_value(1), run_time=7.5, rate_func=smooth)

        # Three takeaways stay attached to the combined diagram, rather than replacing it.
        takeaway_one = formula(r"\partial_x f=2,\quad\partial_y f=4",
                               "∂x f = 2    ∂y f = 4", 24, CYAN)
        takeaway_two = formula(r"\mathbf u_{\nabla}=(1/\sqrt5,2/\sqrt5)",
                               "u∇ = (1/√5, 2/√5)", 23, WHITE)
        takeaway_three = formula(r"D_{\max}=2\sqrt5", "Dmax = 2√5", 25, AMBER)
        takeaway_row = VGroup(takeaway_one, takeaway_two, takeaway_three)
        takeaway_row.arrange(RIGHT, buff=0.42)
        takeaway_row.to_edge(DOWN, buff=0.38)
        self.add_fixed_in_frame_mobjects(takeaway_row)
        self.play(LaggedStart(*[FadeIn(item, shift=0.1 * UP) for item in takeaway_row],
                              lag_ratio=0.25), run_time=1.4)
        self.wait(1.5)
        self.move_camera(phi=65 * DEGREES, theta=-42 * DEGREES, zoom=0.9, run_time=2.2)

        closing = body("Coordinate change → gradient → steepest increase.", 18, WHITE)
        closing.move_to(RIGHT * 3.65 + DOWN * 2.5)
        disclosure = caption("Created with AI assistance  •  Manim Community Edition", 15)
        disclosure.to_edge(DOWN, buff=0.12)
        self.add_fixed_in_frame_mobjects(closing, disclosure)
        self.play(FadeOut(heading), FadeOut(grad_rule), FadeOut(at_point), FadeOut(unit_rule),
                  FadeIn(closing), FadeIn(disclosure), run_time=0.8)
        self.move_camera(phi=57 * DEGREES, theta=-18 * DEGREES, zoom=0.91, run_time=2.5)
        self.play(t.animate.set_value(0), run_time=3.2, rate_func=smooth)
        self.wait(5.6)

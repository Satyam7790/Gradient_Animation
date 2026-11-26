"""Scene 4: assemble the gradient and measure every direction around P."""

from manim import *

from utils.animation_helpers import bowl_surface, coordinate_grid, surface_trace, xy_arrow
from utils.colors import AMBER, BACKGROUND, CYAN, LIGHT_BLUE, MUTED, WHITE
from utils.math_helpers import f
from utils.styling import body, caption, formula


class GradientRevealScene(ThreeDScene):
    def construct(self):
        self.camera.background_color = BACKGROUND

        # First composition is a genuinely top-down input plane.
        plane_axes = ThreeDAxes(
            x_range=(-2.0, 5.0, 1), y_range=(-2.0, 5.0, 1), z_range=(0, 8, 2),
            x_length=7.7, y_length=7.7, z_length=1.8,
            axis_config={"color": MUTED, "stroke_width": 1.05, "include_tip": True},
        )
        self.set_camera_orientation(phi=0.01 * DEGREES, theta=-90 * DEGREES, zoom=0.91)
        self.play(Create(plane_axes), run_time=1.4)

        p = (1.0, 1.0)
        p_dot = Dot3D(plane_axes.c2p(*p, 0.05), radius=0.09, color=WHITE)
        p_tag = formula(r"P=(1,1)", "P = (1, 1)", 26, WHITE)
        p_tag.next_to(p_dot, UL, buff=0.14)
        self.play(FadeIn(p_dot), FadeIn(p_tag), run_time=0.8)

        # Draw the two partial derivatives head-to-tail, with actual coordinate values.
        dx = xy_arrow(plane_axes, p, (2, 0), CYAN, thickness=0.034)
        dy = xy_arrow(plane_axes, (3, 1), (0, 4), LIGHT_BLUE, thickness=0.034)
        dx_label = formula(r"(2,0)", "(2, 0)", 27, CYAN).move_to(plane_axes.c2p(2.1, 0.65, 0.1))
        dy_label = formula(r"(0,4)", "(0, 4)", 27, LIGHT_BLUE).move_to(plane_axes.c2p(3.55, 3.0, 0.1))
        self.play(Create(dx), FadeIn(dx_label), run_time=1.6)
        self.play(Create(dy), FadeIn(dy_label), run_time=1.8)

        addition = formula(
            r"(2,0)+(0,4)=(2,4)", "(2, 0) + (0, 4) = (2, 4)", 34, WHITE
        ).to_corner(UL, buff=0.38)
        self.add_fixed_in_frame_mobjects(addition)
        self.play(FadeIn(addition), run_time=0.7)
        gradient = xy_arrow(plane_axes, p, (2, 4), AMBER, thickness=0.062)
        gradient_label = formula(
            r"\nabla f(1,1)=(2,4)", "∇f(1, 1) = (2, 4)", 34, AMBER
        ).to_corner(UR, buff=0.38)
        self.add_fixed_in_frame_mobjects(gradient_label)
        self.play(FadeOut(dx), FadeOut(dy), FadeOut(dx_label), FadeOut(dy_label),
                  Create(gradient), FadeIn(gradient_label), run_time=1.4)
        self.wait(1.2)

        # Direction exploration: a unit arrow circles P while a signed rate updates.
        theta = ValueTracker(-PI / 2)
        aligned = ValueTracker(0)
        circle = ParametricFunction(
            lambda a: plane_axes.c2p(1 + 1.05 * np.cos(a), 1 + 1.05 * np.sin(a), 0.08),
            t_range=(0, TAU), color=LIGHT_BLUE, stroke_width=1.6,
        ).set_fill(opacity=0).set_stroke(color=LIGHT_BLUE, width=1.6, opacity=0.65)
        direction = always_redraw(
            lambda: Arrow(
                start=plane_axes.c2p(1, 1, 0.09),
                end=plane_axes.c2p(1 + 1.0 * np.cos(theta.get_value()),
                                   1 + 1.0 * np.sin(theta.get_value()), 0.09),
                color=AMBER if aligned.get_value() > 0.5 else CYAN,
                buff=0, stroke_width=3.2, max_tip_length_to_length_ratio=0.22,
            )
        )
        directional_formula = formula(
            r"D_{\mathbf u}f=2\cos\theta+4\sin\theta",
            "Dᵤf = 2cos θ + 4sin θ", 30, WHITE,
        ).to_corner(UL, buff=0.36)
        self.add_fixed_in_frame_mobjects(directional_formula)
        self.play(Create(circle), FadeIn(direction), FadeOut(addition),
                  FadeOut(gradient_label), run_time=1.0)
        self.play(FadeIn(directional_formula), run_time=0.6)

        meter = NumberLine(
            x_range=(-5, 5, 1), length=5.2,
            include_numbers=False, include_tip=True,
            color=MUTED, stroke_width=2,
        ).to_edge(DOWN, buff=0.56)
        meter_label = caption("directional derivative", 22).next_to(meter, UP, buff=0.1)
        meter_ticks = VGroup(
            Text("−4", font_size=22, color=LIGHT_BLUE).move_to(meter.n2p(-4) + DOWN * 0.22),
            Text("0", font_size=22, color=WHITE).move_to(meter.n2p(0) + DOWN * 0.22),
            Text("+4", font_size=22, color=AMBER).move_to(meter.n2p(4) + DOWN * 0.22),
        )
        meter_dot = always_redraw(
            lambda: Dot(meter.n2p(2 * np.cos(theta.get_value()) +
                                   4 * np.sin(theta.get_value())),
                        radius=0.09, color=AMBER)
        )
        self.add_fixed_in_frame_mobjects(meter, meter_label, meter_ticks, meter_dot)
        self.play(Create(meter), FadeIn(meter_label), FadeIn(meter_ticks), FadeIn(meter_dot),
                  run_time=0.8)
        theta_star = np.arctan2(4, 2)
        self.play(theta.animate.set_value(0), run_time=1.2, rate_func=smooth)
        self.wait(0.7)
        self.play(theta.animate.set_value(PI / 2), run_time=1.2, rate_func=smooth)
        self.wait(0.7)
        self.play(theta.animate.set_value(theta_star), run_time=1.2, rate_func=smooth)
        self.wait(1.0)
        self.play(theta.animate.set_value(theta_star + TAU), run_time=10.0, rate_func=linear)

        maximum = formula(
            r"D_{\max}=|\nabla f|=2\sqrt5\approx4.47",
            "Dmax = |∇f| = 2√5 ≈ 4.47", 34, AMBER,
        ).to_corner(UL, buff=0.36).shift(DOWN * 0.45)
        unit_direction = formula(
            r"\widehat{\mathbf u}_{\nabla}=(1/\sqrt5,2/\sqrt5)",
            "u∇ = (1/√5, 2/√5)", 30, WHITE,
        ).next_to(maximum, DOWN, aligned_edge=RIGHT, buff=0.18)
        max_panel = BackgroundRectangle(
            VGroup(maximum, unit_direction), color=BACKGROUND, fill_opacity=0.92, buff=0.12
        )
        self.add_fixed_in_frame_mobjects(max_panel, maximum, unit_direction)
        self.play(FadeOut(directional_formula), FadeIn(max_panel),
                  FadeIn(maximum), FadeIn(unit_direction),
                  run_time=0.8)
        self.play(aligned.animate.set_value(1), run_time=0.4)
        self.wait(2.4)

        # Return to 3D. The amber arrow remains on the input plane; only its lift
        # follows the bowl, making the vector's domain explicit.
        self.play(FadeOut(plane_axes), FadeOut(p_dot), FadeOut(p_tag), FadeOut(gradient),
                  FadeOut(circle), FadeOut(direction), FadeOut(meter), FadeOut(meter_label),
                  FadeOut(meter_ticks), FadeOut(meter_dot), FadeOut(maximum),
                  FadeOut(unit_direction), FadeOut(max_panel),
                  run_time=1.2)
        axes = ThreeDAxes(
            x_range=(-2.4, 3.2, 1), y_range=(-2.4, 3.2, 1), z_range=(0, 22, 4),
            x_length=7.2, y_length=7.2, z_length=4.5,
            axis_config={"color": MUTED, "stroke_width": 0.95, "include_tip": True},
        )
        grid = coordinate_grid(axes, domain=2.55, count=9, lift=1,
                               stroke_width=0.72, opacity=0.53)
        surface = bowl_surface(axes, resolution=(38, 38), domain=2.55, opacity=0.29)
        self.set_camera_orientation(phi=0.01 * DEGREES, theta=-90 * DEGREES, zoom=0.93)
        self.play(Create(axes), run_time=0.8)
        self.play(FadeIn(surface), Create(grid), run_time=3.2)
        self.move_camera(phi=64 * DEGREES, theta=-40 * DEGREES, zoom=0.93, run_time=3.6)

        p_surface = Dot3D(axes.c2p(1, 1, 3), radius=0.095, color=WHITE)
        p_floor = Dot3D(axes.c2p(1, 1, 0.06), radius=0.075, color=WHITE)
        projection = DashedLine(axes.c2p(1, 1, 0.06), axes.c2p(1, 1, 3),
                                dash_length=0.1, color=LIGHT_BLUE, stroke_width=2.4)
        short_gradient = xy_arrow(axes, (1, 1), (0.52, 1.04), AMBER, thickness=0.052)
        lift_path = surface_trace(axes, (1, 1), (1 / np.sqrt(5), 2 / np.sqrt(5)),
                                  distance=0.72, color=CYAN)
        plane_label = caption("amber vector: input plane     cyan path: lifted onto the surface", 21)
        plane_label.to_edge(DOWN, buff=0.34)
        self.add_fixed_in_frame_mobjects(plane_label)
        self.play(FadeIn(p_surface), FadeIn(p_floor), Create(projection),
                  Create(short_gradient), Create(lift_path), FadeIn(plane_label),
                  run_time=1.5)

        x_route = surface_trace(axes, (1, 1), (1, 0), distance=0.65, color=CYAN)
        y_route = surface_trace(axes, (1, 1), (0, 1), distance=0.65, color=LIGHT_BLUE)
        rate_label = formula(r"D_{(1,0)}f=2", "x direction: rate = 2", 27, CYAN)
        rate_label.to_corner(UR, buff=0.38)
        self.add_fixed_in_frame_mobjects(rate_label)
        x_dot = Dot3D(axes.c2p(1, 1, 3), radius=0.085, color=WHITE)
        self.play(Create(x_route), FadeIn(x_dot), FadeIn(rate_label), run_time=0.8)
        self.play(MoveAlongPath(x_dot, x_route), run_time=2.3, rate_func=smooth)
        self.wait(0.6)
        self.play(FadeOut(x_dot), FadeOut(x_route), FadeOut(rate_label), run_time=0.4)

        rate_label_y = formula(r"D_{(0,1)}f=4", "y direction: rate = 4", 27, LIGHT_BLUE)
        rate_label_y.to_corner(UR, buff=0.38)
        self.add_fixed_in_frame_mobjects(rate_label_y)
        y_dot = Dot3D(axes.c2p(1, 1, 3), radius=0.085, color=WHITE)
        self.play(Create(y_route), FadeIn(y_dot), FadeIn(rate_label_y), run_time=0.8)
        self.play(MoveAlongPath(y_dot, y_route), run_time=2.3, rate_func=smooth)
        self.wait(0.6)
        self.play(FadeOut(y_dot), FadeOut(y_route), FadeOut(rate_label_y), run_time=0.4)

        travel = ValueTracker(0)
        moving_point = always_redraw(
            lambda: Dot3D(
                axes.c2p(
                    1 + 0.72 * travel.get_value() / np.sqrt(5),
                    1 + 1.44 * travel.get_value() / np.sqrt(5),
                    f(1 + 0.72 * travel.get_value() / np.sqrt(5),
                      1 + 1.44 * travel.get_value() / np.sqrt(5)),
                ), radius=0.085, color=WHITE,
            )
        )
        self.add(moving_point)
        height_line = always_redraw(
            lambda: DashedLine(
                axes.c2p(1 + 0.72 * travel.get_value() / np.sqrt(5),
                         1 + 1.44 * travel.get_value() / np.sqrt(5), 0.06),
                axes.c2p(1 + 0.72 * travel.get_value() / np.sqrt(5),
                         1 + 1.44 * travel.get_value() / np.sqrt(5),
                         f(1 + 0.72 * travel.get_value() / np.sqrt(5),
                           1 + 1.44 * travel.get_value() / np.sqrt(5))),
                color=LIGHT_BLUE, dash_length=0.09, stroke_width=2.4,
            )
        )
        self.add(height_line)
        self.play(travel.animate.set_value(1), run_time=8.5, rate_func=smooth)
        self.move_camera(phi=57 * DEGREES, theta=-12 * DEGREES, zoom=0.98, run_time=2.7)

        inequality = formula(
            r"D_{\mathbf u}f=\nabla f\cdot\mathbf u\leq|\nabla f|",
            "Dᵤf = ∇f · u ≤ |∇f|", 30, AMBER,
        ).to_corner(UR, buff=0.38)
        self.add_fixed_in_frame_mobjects(inequality)
        self.play(FadeIn(inequality), run_time=0.75)
        self.wait(8.45)

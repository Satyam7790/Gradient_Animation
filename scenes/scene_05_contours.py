"""Scene 5: level curves, a moving normal, and a changing height."""

from manim import *

from utils.animation_helpers import bowl_surface, contour_curve, xy_arrow
from utils.colors import AMBER, BACKGROUND, BLUE, CYAN, LIGHT_BLUE, MUTED, WHITE
from utils.math_helpers import f
from utils.styling import body, caption, formula, live_decimal


class ContourScene(ThreeDScene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        axes = ThreeDAxes(
            x_range=(-3, 3, 1), y_range=(-2, 2, 1), z_range=(0, 15, 3),
            x_length=7.5, y_length=5.4, z_length=2.2,
            axis_config={"color": MUTED, "stroke_width": 1.0, "include_tip": True},
        )
        surface = bowl_surface(axes, resolution=(34, 34), domain=2.15, opacity=0.36)
        self.set_camera_orientation(phi=61 * DEGREES, theta=-42 * DEGREES, zoom=1.03)
        self.play(FadeIn(axes), FadeIn(surface), run_time=2.8)
        p_surface = Dot3D(axes.c2p(1, 1, 3), radius=0.09, color=WHITE)
        gradient_3d = xy_arrow(axes, (1, 1), (0.38, 0.76), AMBER, thickness=0.05)
        self.play(FadeIn(p_surface), Create(gradient_3d), run_time=1.0)

        # The camera turns until height disappears and only equal-height sets remain.
        self.move_camera(phi=0.01 * DEGREES, theta=-90 * DEGREES, zoom=1.12, run_time=2.8)
        self.play(FadeOut(surface), FadeOut(p_surface), FadeOut(gradient_3d), run_time=1.0)

        header = formula(r"x^2+2y^2=c", "x² + 2y² = c", 34, WHITE)
        header.to_edge(UP, buff=0.34)
        self.add_fixed_in_frame_mobjects(header)
        self.play(Create(axes), FadeIn(header), run_time=0.8)

        levels = [0.75, 1.5, 3.0, 4.5, 6.0]
        curves = []
        for level in levels:
            color = CYAN if level == 3.0 else BLUE
            width = 4.1 if level == 3.0 else 2.0
            curve = contour_curve(axes, level, color=color, stroke_width=width)
            curves.append(curve)
            self.play(Create(curve), run_time=0.9 if level != 3.0 else 1.2)
        self.wait(0.5)

        level_labels = VGroup(
            formula(r"c=1.5", "c = 1.5", 22, LIGHT_BLUE).move_to(axes.c2p(-1.58, 0.7, 0.08)),
            formula(r"c=3", "c = 3", 26, CYAN).move_to(axes.c2p(1.62, 1.02, 0.08)),
            formula(r"c=6", "c = 6", 22, LIGHT_BLUE).move_to(axes.c2p(-2.48, -0.08, 0.08)),
        )
        self.play(FadeIn(level_labels), run_time=0.6)

        p = Dot3D(axes.c2p(1, 1, 0.09), radius=0.09, color=WHITE)
        p_label = formula(r"P=(1,1),\quad f(P)=3", "P = (1, 1),  f(P) = 3",
                          25, WHITE)

        # At P, the gradient and a tangent to c=3 meet at a right angle.
        gradient_arrow = xy_arrow(axes, (1, 1), (0.42, 0.84), AMBER, thickness=0.052)
        tangent_arrow = xy_arrow(axes, (1, 1), (0.42, -0.21), LIGHT_BLUE, thickness=0.038)
        grad_label = formula(r"\nabla f=(2,4)", "∇f = (2, 4)", 25, AMBER)
        tangent_label = formula(r"\mathbf t=(2,-1)", "t = (2, −1)", 25, LIGHT_BLUE)
        vector_legend = VGroup(p_label, grad_label, tangent_label)
        vector_legend.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        vector_legend.to_corner(UL, buff=0.34).shift(DOWN * 0.58)
        vector_legend_back = BackgroundRectangle(
            vector_legend, color=BACKGROUND, fill_opacity=0.9, buff=0.11
        )
        self.add_fixed_in_frame_mobjects(vector_legend_back, vector_legend)
        self.play(FadeIn(p), FadeIn(vector_legend_back), FadeIn(vector_legend), run_time=0.6)
        self.play(Create(gradient_arrow), Create(tangent_arrow),
                  run_time=1.3)

        n = np.array([1 / np.sqrt(5), 2 / np.sqrt(5)])
        t = np.array([2 / np.sqrt(5), -1 / np.sqrt(5)])
        size = 0.22
        corner = VMobject(color=WHITE, stroke_width=2.2)
        corner.set_points_as_corners([
            axes.c2p(*(np.array([1, 1]) + size * n), 0.1),
            axes.c2p(*(np.array([1, 1]) + size * (n + t)), 0.1),
            axes.c2p(*(np.array([1, 1]) + size * t), 0.1),
        ])
        perpendicular = formula(
            r"(2,4)\cdot(2,-1)=0", "(2, 4) · (2, −1) = 0", 27, AMBER
        ).to_corner(UR, buff=0.34)
        perpendicular_back = BackgroundRectangle(
            perpendicular, color=BACKGROUND, fill_opacity=0.92, buff=0.12
        )
        self.add_fixed_in_frame_mobjects(perpendicular_back, perpendicular)
        self.play(Create(corner), FadeIn(perpendicular_back), FadeIn(perpendicular), run_time=0.8)
        self.move_camera(phi=0.01 * DEGREES, theta=-90 * DEGREES, zoom=1.24,
                         frame_center=axes.c2p(1, 1, 0), run_time=1.8)
        self.wait(0.9)
        self.move_camera(phi=0.01 * DEGREES, theta=-90 * DEGREES, zoom=1.04,
                         frame_center=ORIGIN, run_time=1.8)

        # One full contour trip keeps the level unchanged as its normal rotates.
        parameter = ValueTracker(np.arctan2(np.sqrt(2), 1))

        def contour_xy():
            angle = parameter.get_value()
            return (np.sqrt(3) * np.cos(angle), np.sqrt(1.5) * np.sin(angle))

        moving_p = always_redraw(
            lambda: Dot3D(axes.c2p(*contour_xy(), 0.1), radius=0.085, color=WHITE)
        )

        def moving_gradient():
            x, y = contour_xy()
            start = axes.c2p(x, y, 0.11)
            end = axes.c2p(x + 0.34 * x, y + 0.68 * y, 0.11)
            return Arrow(start, end, color=AMBER, buff=0, stroke_width=3.2,
                         max_tip_length_to_length_ratio=0.22)

        def moving_tangent():
            angle = parameter.get_value()
            tx = -np.sqrt(3) * np.sin(angle)
            ty = np.sqrt(1.5) * np.cos(angle)
            norm = np.hypot(tx, ty)
            x, y = contour_xy()
            start = axes.c2p(x, y, 0.11)
            end = axes.c2p(x + 0.4 * tx / norm, y + 0.4 * ty / norm, 0.11)
            return Arrow(start, end, color=LIGHT_BLUE, buff=0, stroke_width=2.7,
                         max_tip_length_to_length_ratio=0.24)

        def moving_corner():
            x, y = contour_xy()
            normal = np.array([2 * x, 4 * y], dtype=float)
            tangent = np.array([-2 * y, x], dtype=float)
            normal /= np.linalg.norm(normal)
            tangent /= np.linalg.norm(tangent)
            origin = np.array([x, y])
            tick = 0.15
            mark = VMobject(color=WHITE, stroke_width=1.8)
            mark.set_points_as_corners([
                axes.c2p(*(origin + tick * normal), 0.11),
                axes.c2p(*(origin + tick * (normal + tangent)), 0.11),
                axes.c2p(*(origin + tick * tangent), 0.11),
            ])
            return mark

        normal_arrow = always_redraw(moving_gradient)
        tangent_arrow_live = always_redraw(moving_tangent)
        corner_live = always_redraw(moving_corner)
        level_readout = formula(r"f(x,y)=3\quad\text{along this curve}",
                                "f(x, y) = 3 along this curve", 25, CYAN)
        level_readout.to_edge(DOWN, buff=0.36)
        self.add_fixed_in_frame_mobjects(level_readout)
        self.play(FadeOut(gradient_arrow), FadeOut(tangent_arrow), FadeOut(corner),
                  FadeOut(vector_legend_back), FadeOut(vector_legend),
                  FadeOut(perpendicular_back), FadeOut(perpendicular),
                  FadeOut(p), FadeIn(moving_p), FadeIn(normal_arrow), FadeIn(tangent_arrow_live),
                  FadeIn(corner_live),
                  FadeIn(level_readout), run_time=0.8)
        self.play(parameter.animate.set_value(parameter.get_value() + TAU),
                  run_time=10.5, rate_func=linear)
        self.wait(2.5)

        # Now step across contours in the gradient direction: the height increases.
        self.move_camera(phi=0.01 * DEGREES, theta=-90 * DEGREES, zoom=1.04,
                         frame_center=ORIGIN, run_time=1.8)
        self.play(FadeOut(normal_arrow), FadeOut(tangent_arrow_live), FadeOut(corner_live),
                  run_time=0.45)
        outward = ValueTracker(0)
        outward_point = always_redraw(
            lambda: Dot3D(
                axes.c2p(1 + 0.45 * outward.get_value() / np.sqrt(5),
                         1 + 0.9 * outward.get_value() / np.sqrt(5), 0.1),
                radius=0.095, color=WHITE,
            )
        )
        outward_path = ParametricFunction(
            lambda s: axes.c2p(1 + 0.45 * s / np.sqrt(5),
                               1 + 0.9 * s / np.sqrt(5), 0.1),
            t_range=(0, 1), color=AMBER, stroke_width=4.2,
        )
        self.play(FadeOut(moving_p), Create(outward_path), FadeIn(outward_point),
                  FadeOut(level_readout), run_time=0.8)
        height_label = formula(r"f(x,y)=", "height f(x, y) =", 27, WHITE)
        height_value = live_decimal(
            lambda: f(1 + 0.45 * outward.get_value() / np.sqrt(5),
                      1 + 0.9 * outward.get_value() / np.sqrt(5)),
            places=2, font_size=33, color=AMBER,
        )
        height_group = VGroup(height_label, height_value).arrange(RIGHT, buff=0.14)
        height_group.to_corner(UL, buff=0.34).shift(DOWN * 0.38)
        self.add_fixed_in_frame_mobjects(height_group)
        self.play(FadeOut(header), FadeOut(level_labels), FadeIn(height_group),
                  outward.animate.set_value(1),
                  run_time=7.5, rate_func=smooth)
        self.move_camera(phi=0.01 * DEGREES, theta=-90 * DEGREES, zoom=0.98, run_time=2.6)

        conclusion = body("Along the contour: no height change. Across it: height rises.",
                          21, WHITE).to_edge(DOWN, buff=0.34)
        self.add_fixed_in_frame_mobjects(conclusion)
        self.play(FadeIn(conclusion), run_time=0.7)
        self.wait(8.35)

"""Scene 2: build a function's surface from its flat input plane."""

from manim import *

from utils.animation_helpers import bowl_surface, coordinate_grid
from utils.colors import AMBER, BACKGROUND, BLUE, CYAN, LIGHT_BLUE, MUTED, WHITE
from utils.math_helpers import f
from utils.styling import body, caption, formula


class SurfaceScene(ThreeDScene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        axes = ThreeDAxes(
            x_range=(-2.5, 2.5, 1), y_range=(-2.5, 2.5, 1), z_range=(0, 14, 2),
            x_length=7.5, y_length=7.5, z_length=3.7,
            axis_config={"color": MUTED, "stroke_width": 1.0, "include_tip": True},
        )
        flat_grid = coordinate_grid(axes, domain=2.0, count=9, lift=0,
                                    stroke_width=0.8, opacity=0.68)
        lifted_grid = coordinate_grid(axes, domain=2.0, count=9, lift=1,
                                      stroke_width=0.85, opacity=0.66)
        surface = bowl_surface(axes, resolution=(38, 38), domain=2.0, opacity=0.3)
        self.set_camera_orientation(phi=72 * DEGREES, theta=-54 * DEGREES, zoom=0.89)

        self.play(Create(axes), run_time=1.1)
        self.play(Create(flat_grid), run_time=2.1)
        equation = formula(
            r"z=f(x,y)=x^2+2y^2", "z = f(x, y) = x² + 2y²", 36, WHITE
        ).to_corner(UL, buff=0.38)
        equation_back = BackgroundRectangle(equation, color=BACKGROUND,
                                            fill_opacity=0.9, buff=0.15)
        self.add_fixed_in_frame_mobjects(equation_back, equation)
        self.play(FadeIn(equation_back), FadeIn(equation), run_time=0.8)

        self.play(Transform(flat_grid, lifted_grid), FadeIn(surface),
                  run_time=5.6, rate_func=smooth)

        input_caption = caption("INPUT  (x, y)", 21).to_corner(DL, buff=0.38)
        output_caption = caption("OUTPUT  z = f(x, y)", 21).to_corner(DR, buff=0.38)
        self.add_fixed_in_frame_mobjects(input_caption, output_caption)
        self.play(FadeIn(input_caption), FadeIn(output_caption), run_time=0.6)

        samples = [(-1.25, -0.8, CYAN), (0.15, 0.8, LIGHT_BLUE), (1.0, 1.0, AMBER)]
        mapping_trackers = []
        mapping_parts = []
        for x, y, color in samples:
            lift = ValueTracker(0)
            input_dot = Dot3D(axes.c2p(x, y, 0.03), radius=0.07, color=color)
            output_dot = always_redraw(
                lambda x=x, y=y, color=color, lift=lift: Dot3D(
                    axes.c2p(x, y, lift.get_value() * f(x, y)),
                    radius=0.09, color=color,
                )
            )
            guide = always_redraw(
                lambda x=x, y=y, color=color, lift=lift: Line(
                    axes.c2p(x, y, 0.03),
                    axes.c2p(x, y, lift.get_value() * f(x, y)),
                    color=color, stroke_width=4.4,
                ).set_z_index(100)
            )
            mapping_trackers.append(lift)
            mapping_parts.append(VGroup(input_dot, output_dot, guide))
            self.add(input_dot, guide, output_dot)
            self.play(lift.animate.set_value(1), run_time=1.65, rate_func=smooth)
        self.wait(0.5)

        # Follow one sample through the whole mapping, with a visible XY-to-height guide.
        self.play(*[FadeOut(part) for part in mapping_parts], run_time=0.45)
        t = ValueTracker(0)

        def xy():
            q = t.get_value()
            return (-1.55 + 2.55 * q, -1.25 + 2.15 * q)

        input_dot = always_redraw(
            lambda: Dot3D(axes.c2p(*xy(), 0.04), radius=0.08, color=CYAN)
        )
        output_dot = always_redraw(
            lambda: Dot3D(axes.c2p(*xy(), f(*xy())), radius=0.1, color=WHITE)
        )
        guide = always_redraw(
            lambda: Line(axes.c2p(*xy(), 0.04), axes.c2p(*xy(), f(*xy())),
                         color=CYAN, stroke_width=4.4).set_z_index(100)
        )
        self.add(guide, input_dot, output_dot)
        self.play(t.animate.set_value(1), run_time=6.7, rate_func=smooth)
        self.move_camera(phi=61 * DEGREES, theta=-12 * DEGREES, zoom=0.96, run_time=3.0)

        point_label = formula(r"P=(1,1),\quad f(P)=3", "P = (1, 1),  f(P) = 3",
                              28, AMBER).to_corner(UR, buff=0.38)
        self.add_fixed_in_frame_mobjects(point_label)
        self.play(FadeIn(point_label), run_time=0.65)
        self.move_camera(phi=53 * DEGREES, theta=-43 * DEGREES, zoom=1.08, run_time=2.5)
        self.wait(11.1)

"""Scene 1: a landscape, a moving traveler, and the question of direction."""

from manim import *

from utils.animation_helpers import bowl_surface, coordinate_grid, surface_trace
from utils.colors import AMBER, BACKGROUND, BLUE, CYAN, LIGHT_BLUE, MUTED, WHITE
from utils.math_helpers import f
from utils.styling import body, caption, title


class HookScene(ThreeDScene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        axes = ThreeDAxes(
            x_range=(-2.5, 2.5, 1), y_range=(-2.5, 2.5, 1), z_range=(0, 14, 2),
            x_length=7.7, y_length=7.7, z_length=3.6,
            axis_config={"color": MUTED, "stroke_width": 1.1, "include_tip": True},
        )
        flat_grid = coordinate_grid(axes, domain=2.0, count=7, lift=0,
                                    stroke_width=0.75, opacity=0.52)
        lifted_grid = coordinate_grid(axes, domain=2.0, count=7, lift=1,
                                      stroke_width=0.9, opacity=0.65)
        surface = bowl_surface(axes, resolution=(34, 34), domain=2.0, opacity=0.27)
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES, zoom=0.92)

        # Begin on an actual coordinate plane, then bend that same mesh into a landscape.
        self.play(Create(axes), run_time=1.3)
        self.play(Create(flat_grid), run_time=2.0)
        self.play(Transform(flat_grid, lifted_grid), FadeIn(surface), run_time=4.6,
                  rate_func=smooth)

        path_tracker = ValueTracker(0)

        def travel_xy():
            u = path_tracker.get_value()
            return (-1.65 + 2.65 * u, -1.45 + 2.2 * u)

        traveler = always_redraw(
            lambda: Dot3D(
                axes.c2p(*travel_xy(), f(*travel_xy())),
                radius=0.085, color=WHITE,
            )
        )
        trail = TracedPath(traveler.get_center, stroke_color=CYAN, stroke_width=3.5)
        self.add(trail, traveler)
        self.play(path_tracker.animate.set_value(1), run_time=5.2, rate_func=smooth)
        self.wait(0.6)

        p = (1.0, 1.0)
        self.play(FadeOut(traveler), FadeOut(trail), run_time=0.45)
        point = Dot3D(axes.c2p(1, 1, 3), radius=0.095, color=WHITE)
        ring = Circle(radius=0.16, color=AMBER, stroke_width=2.4).move_to(axes.c2p(1, 1, 3))
        self.play(FadeIn(point, scale=0.6), Create(ring), run_time=0.7)

        candidates = [
            ((1, 0), 0.68, CYAN),
            ((0, 1), 0.68, LIGHT_BLUE),
            ((1 / np.sqrt(5), 2 / np.sqrt(5)), 0.68, AMBER),
            ((-1 / np.sqrt(5), -2 / np.sqrt(5)), 0.68, BLUE),
        ]
        routes = [surface_trace(axes, p, direction, distance=length, color=color)
                  for direction, length, color in candidates]
        self.play(LaggedStart(*[Create(route) for route in routes], lag_ratio=0.25),
                  run_time=3.6)

        rates = body("Same input step length   •   local rates at P: 2   |   4   |   4.47   |   −4.47",
                     23, WHITE).to_edge(UP, buff=0.34)
        rates_back = BackgroundRectangle(rates, color=BACKGROUND, fill_opacity=0.88, buff=0.12)
        self.add_fixed_in_frame_mobjects(rates_back, rates)
        self.play(FadeIn(rates_back), FadeIn(rates), run_time=0.7)
        self.move_camera(phi=59 * DEGREES, theta=-34 * DEGREES, zoom=1.02, run_time=3.2)

        question = body("How can we find the fastest uphill direction?", 31, WHITE)
        question.to_edge(DOWN, buff=0.46)
        self.add_fixed_in_frame_mobjects(question)
        self.play(FadeIn(question, shift=0.15 * UP), run_time=0.9)
        self.wait(2.0)

        # Clear the complete landscape and its fixed labels into the dark navy
        # background, then let the title become the first thing on screen.
        self.play(*[FadeOut(mob) for mob in list(self.mobjects)],
                  run_time=0.85, rate_func=smooth)
        self.remove_fixed_in_frame_mobjects(rates_back, rates, question)
        self.wait(0.5)

        glyphs = VGroup(*(title(letter, 80, WHITE) for letter in "GRADIENT"))
        glyphs.arrange(RIGHT, buff=0.08)
        glyphs.move_to(0.34 * UP)
        for glyph in glyphs:
            glyph.shift(0.14 * DOWN).set_opacity(0)
        self.add_fixed_in_frame_mobjects(*glyphs)
        self.play(
            AnimationGroup(
                *[glyph.animate.shift(0.14 * UP).set_opacity(1) for glyph in glyphs],
                lag_ratio=0.28,
            ),
            run_time=1.2,
            rate_func=smooth,
        )
        self.wait(1.2)

        subtitle = body("FINDING THE STEEPEST DIRECTION", 26, LIGHT_BLUE)
        subtitle.next_to(glyphs, DOWN, buff=0.25)
        self.add_fixed_in_frame_mobjects(subtitle)
        self.play(FadeIn(subtitle, shift=0.08 * UP), run_time=0.65,
                  rate_func=smooth)
        # Keep the chapter card legible while preserving the original Scene 1
        # endpoint, so all following scene timings remain unchanged.
        self.wait(4.3)
        self.play(FadeOut(glyphs), FadeOut(subtitle), run_time=0.8,
                  rate_func=smooth)

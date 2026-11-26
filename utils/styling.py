"""Typography and composition helpers shared by all scenes.

Use MathTex whenever a TeX distribution is available. The Unicode fallback
keeps the project renderable while a local TeX distribution is being installed.
"""

from shutil import which

from manim import DecimalNumber, MathTex, Text

from .colors import WHITE, MUTED

FONT = "Avenir Next"
HAS_TEX = which("latex") is not None and which("dvisvgm") is not None


def title(text: str, font_size: int = 42, color=WHITE) -> Text:
    return Text(text, font=FONT, weight="SEMIBOLD", font_size=font_size, color=color)


def body(text: str, font_size: int = 27, color=WHITE) -> Text:
    return Text(text, font=FONT, font_size=font_size, color=color, line_spacing=0.8)


def caption(text: str, font_size: int = 22) -> Text:
    return Text(text, font=FONT, font_size=font_size, color=MUTED)


def formula(tex: str, fallback: str, font_size: int = 30, color=WHITE):
    """Typeset mathematics with MathTex, with a readable local fallback."""
    if HAS_TEX:
        return MathTex(tex, font_size=font_size, color=color)
    return Text(fallback, font=FONT, font_size=font_size, color=color)


def live_decimal(value_fn, places: int = 2, font_size: int = 28, color=WHITE):
    """A live numeric label that also works without a local TeX installation."""
    if HAS_TEX:
        number = DecimalNumber(value_fn(), num_decimal_places=places,
                               font_size=font_size, color=color)
        number.add_updater(lambda m: m.set_value(value_fn()))
        return number
    number = Text(f"{value_fn():.{places}f}", font=FONT,
                  font_size=font_size, color=color)

    def refresh(mobject):
        center = mobject.get_center()
        replacement = Text(f"{value_fn():.{places}f}", font=FONT,
                           font_size=font_size, color=color).move_to(center)
        mobject.become(replacement)

    number.add_updater(refresh)
    return number

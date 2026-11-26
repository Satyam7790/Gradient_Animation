"""Build a six-page, 16:9 visual storyboard PDF with ReportLab."""

from pathlib import Path
from math import cos, sin, sqrt

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "storyboard.pdf"
PAGE_W, PAGE_H = 960, 540

BG = colors.HexColor("#10131C")
PANEL = colors.HexColor("#151C29")
BLUE = colors.HexColor("#438DFF")
LIGHT_BLUE = colors.HexColor("#76C9FF")
CYAN = colors.HexColor("#47D7E5")
AMBER = colors.HexColor("#E5A45B")
WHITE = colors.HexColor("#F2F3F7")
MUTED = colors.HexColor("#8A93A5")

BODY = ParagraphStyle("Body", fontName="Helvetica", fontSize=11.5,
                      leading=15.5, textColor=WHITE)
SMALL = ParagraphStyle("Small", fontName="Helvetica", fontSize=10,
                       leading=13.5, textColor=MUTED)

SCENES = [
    {
        "time": "0:00 - 0:35", "title": "THE HOOK",
        "goal": "Turn a familiar uphill choice into a mathematical question.",
        "visual": "Begin with animated x-y grid lines. Bend the same mesh into the blue landscape, trace a traveler, then fan four equal-step routes from P with rise values.",
        "screen": "Same step length  |  rises: 2, 4, 4.47, −4.47  |  Which direction rises fastest?",
        "cue": "Imagine standing on a smooth landscape. Several steps are possible from one point, but each changes height by a different amount. Which gives the fastest increase?",
        "diagram": "bowl",
    },
    {
        "time": "0:35 - 1:15", "title": "THE SURFACE",
        "goal": "Read a two-variable function as a height map.",
        "visual": "Start with a flat input grid, lift that mesh into a blue wireframe bowl, map three colored input points to different heights, then orbit and close in on P.",
        "screen": "z = f(x,y) = x^2 + 2y^2  |  INPUT (x,y) → OUTPUT z",
        "cue": "The rule takes an input pair and assigns one height. The surface is the entire two-input function drawn in one view.",
        "diagram": "surface",
    },
    {
        "time": "1:15 - 2:05", "title": "PARTIAL DERIVATIVES",
        "goal": "See each partial derivative as a slice slope.",
        "visual": "Sweep a point along each vertical cut. In x, bring a secant toward the tangent and mark rise/run; rotate to the y cut and repeat. Finish with two side-by-side graphs whose tangent slopes are 2 and 4.",
        "screen": "f(x,1)=x^2+2  |  f(1,y)=1+2y^2  |  slopes at P: 2 and 4",
        "cue": "Hold y at one and move in x. The secant slope becomes the tangent slope as the points meet. Then hold x at one; the second slice is steeper at P.",
        "diagram": "partials",
    },
    {
        "time": "2:05 - 3:15", "title": "THE GRADIENT",
        "goal": "Combine coordinate rates and demonstrate steepest increase.",
        "visual": "From above, draw (2,0) and (0,4) head-to-tail into a prominent amber (2,4). Rotate a unit arrow around P while a rate meter moves through 2cos(theta)+4sin(theta), peaks at 2sqrt(5), then lift the direction onto the bowl.",
        "screen": "(2,0)+(0,4)=(2,4)  |  D_u f=2cos(theta)+4sin(theta)  |  max=2sqrt(5)",
        "cue": "Watch the rate change as the unit direction turns. It peaks when the arrow points with the gradient. The amber vector lives in the input plane; its cyan route is the lift on the bowl.",
        "diagram": "gradient",
    },
    {
        "time": "3:15 - 4:15", "title": "THE CONTOUR MAP",
        "goal": "Connect constant height with perpendicularity.",
        "visual": "Turn the bowl into a top-down map of labeled ellipses. Carry a point around c=3 while the amber gradient and cyan tangent rotate together with a right-angle marker; then step outward and watch the height number rise.",
        "screen": "x^2 + 2y^2 = c  |  (2,4) dot (2,-1) = 0",
        "cue": "Height stays constant along a contour, so the rate along its tangent is zero. The gradient must be perpendicular to that tangent.",
        "diagram": "contours",
    },
    {
        "time": "4:15 - 5:00", "title": "VISUAL CONCLUSION",
        "goal": "Bring the definition, numerical result, and takeaways together.",
        "visual": "Keep a large 3D landscape on the left and a contour inset on the right. Animate matching points across both, show coordinate slopes, the gradient and its unit direction, then reveal three compact takeaways without replacing the geometry.",
        "screen": "grad f=(2x,4y)  |  at P: (2,4)  |  unit direction=(1/sqrt(5),2/sqrt(5))  |  max rate=2sqrt(5)",
        "cue": "At P the coordinate rates are two and four. Their vector points in the direction of greatest increase, and it crosses the level curve at a right angle.",
        "diagram": "conclusion",
    },
]


def draw_text(c, text, x, y, size, color=WHITE, bold=False):
    c.setFillColor(color)
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.drawString(x, y, text)


def draw_para(c, text, x, top, width, style=BODY):
    p = Paragraph(escape(text), style)
    _, height = p.wrap(width, PAGE_H)
    p.drawOn(c, x, top - height)
    return height


def arrow(c, x1, y1, x2, y2, color=AMBER, width=3, head=9):
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setLineWidth(width)
    c.line(x1, y1, x2, y2)
    dx, dy = x2 - x1, y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    path = c.beginPath()
    path.moveTo(x2, y2)
    path.lineTo(x2 - head * ux + 0.52 * head * px, y2 - head * uy + 0.52 * head * py)
    path.lineTo(x2 - head * ux - 0.52 * head * px, y2 - head * uy - 0.52 * head * py)
    path.close()
    c.drawPath(path, fill=1, stroke=0)


def axes(c, x, y, w, h):
    c.setStrokeColor(MUTED)
    c.setLineWidth(1)
    c.line(x + 28, y + 24, x + w - 20, y + 24)
    c.line(x + 28, y + 24, x + 28, y + h - 18)


def draw_diagram(c, kind, x, y, w, h):
    c.setFillColor(PANEL)
    c.roundRect(x, y, w, h, 12, fill=1, stroke=0)
    c.saveState()
    c.translate(x, y)
    if kind == "bowl":
        # A mesh bending up from a flat input plane.
        c.setStrokeColor(MUTED)
        c.setLineWidth(0.7)
        for offset in range(5):
            y0 = 52 + offset * 12
            c.line(42, y0, 172, y0 + 52)
            x0 = 48 + offset * 28
            c.line(x0, 48, x0 + 83, 112)
        path = c.beginPath()
        path.moveTo(35, 184)
        path.curveTo(100, 48, 250, 48, 330, 184)
        c.setStrokeColor(BLUE)
        c.setLineWidth(5)
        c.drawPath(path)
        c.setStrokeColor(LIGHT_BLUE)
        c.setLineWidth(1)
        for off in (25, 60, 95, 130):
            c.arc(45 + off, 43, 322 - off / 2, 191, 195, 150)
        px, py = 196, 92
        c.setFillColor(WHITE)
        c.circle(px, py, 5, fill=1, stroke=0)
        c.setStrokeColor(CYAN)
        c.setLineWidth(2.5)
        c.line(100, 88, 196, py)
        c.setFillColor(CYAN)
        c.circle(100, 88, 3.8, fill=1, stroke=0)
        for a, col in ((0.2, CYAN), (0.95, LIGHT_BLUE), (2.1, BLUE), (4.6, AMBER)):
            qx, qy = px + 42 * cos(a), py + 27 * sin(a)
            arrow(c, px, py, qx, qy, col, 2, 7)
    elif kind == "surface":
        axes(c, 18, 10, w - 36, h - 20)
        c.setStrokeColor(BLUE)
        c.setLineWidth(1.4)
        for row in range(5):
            path = c.beginPath()
            base = 70 + row * 15
            path.moveTo(65, base + 70)
            path.curveTo(125, base - 12, 215, base - 12, 300, base + 70)
            c.drawPath(path)
        c.setStrokeColor(LIGHT_BLUE)
        for col in range(5):
            path = c.beginPath()
            start = 76 + col * 40
            path.moveTo(start, 73)
            path.curveTo(start - 20, 115, start + 15, 160, start + 20, 205)
            c.drawPath(path)
        c.setFillColor(CYAN)
        c.circle(162, 74, 5, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.circle(186, 128, 5, fill=1, stroke=0)
        c.setStrokeColor(LIGHT_BLUE)
        c.setDash(3, 3)
        c.line(162, 74, 186, 128)
        c.setDash()
    elif kind == "partials":
        c.setStrokeColor(MUTED)
        c.line(40, 62, 190, 62)
        c.line(220, 62, 370, 62)
        for ox, col, slope in ((45, CYAN, 0.45), (225, LIGHT_BLUE, 0.75)):
            path = c.beginPath()
            path.moveTo(ox, 76)
            path.curveTo(ox + 44, 190, ox + 105, 80, ox + 150, 205)
            c.setStrokeColor(col)
            c.setLineWidth(3)
            c.drawPath(path)
            px, py = ox + 84, 115
            c.setFillColor(WHITE)
            c.circle(px, py, 4, fill=1, stroke=0)
            c.setStrokeColor(AMBER)
            c.setLineWidth(2)
            c.line(px - 30, py - slope * 30, px + 30, py + slope * 30)
            c.setStrokeColor(WHITE)
            c.setLineWidth(1.4)
            c.line(px - 22, py - 0.6 * slope * 22, px + 22,
                   py + 0.6 * slope * 22)
            c.setStrokeColor(CYAN if col == CYAN else LIGHT_BLUE)
            c.line(px + 5, py, px + 26, py)
            c.line(px + 26, py, px + 26, py + slope * 21)
            c.setFillColor(WHITE)
            c.circle(px + 26, py + slope * 21, 3.5, fill=1, stroke=0)
    elif kind == "gradient":
        ox, oy = 120, 82
        axes(c, 15, 10, w - 30, h - 20)
        arrow(c, ox, oy, ox + 80, oy, CYAN, 3, 9)
        arrow(c, ox + 80, oy, ox + 80, oy + 88, LIGHT_BLUE, 3, 9)
        arrow(c, ox, oy, ox + 80, oy + 88, AMBER, 5, 12)
        draw_text(c, "(2, 0)", ox + 10, oy - 20, 10, CYAN)
        draw_text(c, "(0, 4)", ox + 88, oy + 40, 10, LIGHT_BLUE)
        draw_text(c, "grad f = (2,4)", ox + 84, oy + 96, 11, AMBER, True)
        c.setStrokeColor(LIGHT_BLUE)
        c.setLineWidth(1.1)
        c.circle(ox, oy, 48, fill=0, stroke=1)
        arrow(c, ox, oy, ox + 30, oy + 34, CYAN, 2, 7)
        c.setStrokeColor(MUTED)
        c.setLineWidth(3)
        c.line(218, 42, 354, 42)
        c.setStrokeColor(AMBER)
        c.setLineWidth(4)
        c.line(318, 34, 318, 50)
        draw_text(c, "rate changes as u turns", 220, 25, 9, MUTED)
        draw_text(c, "max = 2sqrt(5)", 292, 64, 10, AMBER, True)
    elif kind == "contours":
        cx, cy = 196, 120
        c.setStrokeColor(MUTED)
        c.line(28, cy, w - 25, cy)
        c.line(cx, 35, cx, h - 18)
        for rx, ry, col, lw in ((42, 28, BLUE, 1), (70, 47, BLUE, 1),
                                (98, 65, CYAN, 3), (126, 84, BLUE, 1), (153, 102, BLUE, 1)):
            c.setStrokeColor(col)
            c.setLineWidth(lw)
            c.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, fill=0, stroke=1)
        px, py = cx + 42, cy + 27
        arrow(c, px, py, px + 25, py + 49, AMBER, 4, 10)
        c.setStrokeColor(LIGHT_BLUE)
        c.setLineWidth(3)
        c.line(px - 28, py + 14, px + 28, py - 14)
    elif kind == "conclusion":
        c.setFillColor(BG)
        c.roundRect(28, 24, w - 56, h - 48, 8, fill=1, stroke=0)
        # Split finale: surface on the left, level map on the right.
        surface_path = c.beginPath()
        surface_path.moveTo(38, 138)
        surface_path.curveTo(72, 45, 155, 42, 198, 138)
        c.setStrokeColor(BLUE)
        c.setLineWidth(3)
        c.drawPath(surface_path)
        c.setStrokeColor(LIGHT_BLUE)
        c.setLineWidth(0.8)
        for yy in (75, 90, 106, 122):
            c.arc(53, yy - 20, 182, yy + 50, 190, 150)
        px, py = 117, 88
        c.setFillColor(WHITE)
        c.circle(px, py, 4, fill=1, stroke=0)
        arrow(c, px, py, px + 27, py + 44, AMBER, 3.5, 8)
        cx, cy = 298, 111
        c.setStrokeColor(MUTED)
        c.line(216, cy, 380, cy)
        c.line(cx, 45, cx, 176)
        for radius, col, lw in ((24, BLUE, 1), (43, CYAN, 2.5), (58, BLUE, 1)):
            c.setStrokeColor(col)
            c.setLineWidth(lw)
            c.ellipse(cx - radius, cy - radius * .67, cx + radius, cy + radius * .67,
                      fill=0, stroke=1)
        c.setFillColor(WHITE)
        c.circle(cx + 22, cy + 15, 3.5, fill=1, stroke=0)
        arrow(c, cx + 22, cy + 15, cx + 33, cy + 37, AMBER, 3, 7)
        draw_text(c, "partials → gradient → steepest", 44, 34, 11, WHITE, True)
    c.restoreState()


def build():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(OUTPUT), pagesize=(PAGE_W, PAGE_H), pageCompression=1)
    c.setTitle("The Gradient - Six-Scene Visual Storyboard")
    c.setAuthor("The Gradient project")

    for index, scene in enumerate(SCENES, start=1):
        c.setFillColor(BG)
        c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
        c.setFillColor(BLUE)
        c.rect(0, PAGE_H - 8, PAGE_W, 8, fill=1, stroke=0)

        draw_text(c, f"SCENE {index:02d}  /  {scene['title']}", 46, 490, 24, WHITE, True)
        draw_text(c, scene["time"], 805, 494, 13, AMBER, True)
        draw_text(c, "THE GRADIENT  |  FINDING THE STEEPEST DIRECTION", 47, 468, 9, MUTED)
        c.setStrokeColor(colors.HexColor("#263349"))
        c.setLineWidth(1)
        c.line(46, 452, 914, 452)
        c.line(492, 56, 492, 442)

        left_x, left_w = 48, 420
        top = 427
        for label, text, color in (
            ("TEACHING GOAL", scene["goal"], CYAN),
            ("VISUAL BEATS", scene["visual"], LIGHT_BLUE),
            ("ON-SCREEN TEXT", scene["screen"], AMBER),
            ("NARRATION CUE", scene["cue"], WHITE),
        ):
            draw_text(c, label, left_x, top, 9, color, True)
            top -= 9
            h = draw_para(c, text, left_x, top, left_w, BODY if label != "NARRATION CUE" else SMALL)
            top -= h + 14

        draw_diagram(c, scene["diagram"], 516, 174, 398, 252)
        draw_text(c, "VISUAL STUDY", 518, 153, 9, CYAN, True)
        draw_para(c, "Electric blue surface/grid   |   cyan coordinate changes   |   amber gradient",
                  518, 140, 388, SMALL)

        palette_y = 74
        for label, col, dx in (("SURFACE", BLUE, 0), ("SLICE", CYAN, 95),
                               ("HEIGHT", LIGHT_BLUE, 183), ("GRADIENT", AMBER, 284)):
            c.setFillColor(col)
            c.circle(522 + dx, palette_y, 5, fill=1, stroke=0)
            draw_text(c, label, 532 + dx, palette_y - 3, 8, MUTED, True)

        draw_text(c, f"{index} / 6", 870, 28, 9, MUTED)
        c.showPage()

    c.save()
    print(OUTPUT)


if __name__ == "__main__":
    build()

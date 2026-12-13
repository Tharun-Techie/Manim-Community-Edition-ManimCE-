# ManimGL (3b1b manim / manimlib) - Riemann Hypothesis visualization
# Run with:
#   .venv\Scripts\manimgl.exe scenes\riemann_hypothesis_gl.py RiemannHypothesisGL -w -l --video_dir ./renders --file_name RiemannHypothesisGL
#
# Toggleable offset: change SIGMA to e.g. 0.8 to see the zeta-loop MISS the origin.
#   SIGMA = 0.5 -> hits zero at t1, t2, t3 (critical line)
#   SIGMA != 0.5 -> loop misses origin (no zeros off the line in this range)
#
# NOTE on TexText: the prompt asks for TexText for the Euler product.
# LaTeX (latex/dvisvgm) is not installed in this environment, so TexText would
# fail at compile time. We use Text (Pango, no LaTeX needed) with the same
# content. To switch back once MiKTeX/TeXLive is installed, replace the
# Text(...) equation with:
#   TexText(r"$\zeta(s) = \sum_{n=1}^{\infty} n^{-s} = \prod_{p}(1-p^{-s})^{-1}$")

from manimlib import *
import numpy as np

# ---- toggleable parameter ----
SIGMA = 0.5  # try 0.8 to see off-critical-line behaviour

T_START = 1.0
T_END = 28.0
N_SAMPLES = 500
KNOWN_ZEROS = [14.13472514, 21.02203964, 25.01085758]


def zeta_list(sigma, t_vals):
    import mpmath
    mpmath.mp.dps = 15
    out = []
    for t in t_vals:
        z = complex(mpmath.zeta(sigma + 1j * float(t)))
        out.append(z)
    return out


class RiemannHypothesisGL(Scene):
    def construct(self):
        # ---- title ----
        title = Text("Riemann Hypothesis")
        title.scale(0.7)
        title.to_edge(UP, buff=0.3)
        subtitle = Text("critical strip + zeta(s) winding - ManimGL", color=GREY)
        subtitle.scale(0.35)
        subtitle.next_to(title, DOWN, buff=0.15)

        self.play(Write(title), FadeIn(subtitle, shift=DOWN * 0.2), run_time=1.5)
        self.wait(0.5)

        # ---- planes ----
        left_plane = NumberPlane(
            x_range=(-0.5, 1.5, 0.5),
            y_range=(0.0, 30.0, 5.0),
            width=3.0,
            height=5.2,
            background_line_style={"stroke_color": "#1e3a5f", "stroke_width": 2, "stroke_opacity": 0.9},
        )
        left_plane.shift(LEFT * 3.8 + DOWN * 0.5)

        right_plane = NumberPlane(
            x_range=(-4.0, 4.0, 1.0),
            y_range=(-4.0, 4.0, 1.0),
            width=3.6,
            height=3.6,
            background_line_style={"stroke_color": "#334155", "stroke_width": 2, "stroke_opacity": 0.9},
        )
        right_plane.shift(RIGHT * 3.4 + DOWN * 0.3)

        left_label = Text("s-plane: s = sigma + i t", color=WHITE)
        left_label.scale(0.32)
        left_label.next_to(left_plane, UP, buff=0.2)

        right_label = Text("zeta(s)-plane", color=WHITE)
        right_label.scale(0.32)
        right_label.next_to(right_plane, UP, buff=0.2)

        self.play(FadeIn(left_plane), FadeIn(right_plane), FadeIn(left_label), FadeIn(right_label), run_time=1.5)

        # ---- critical strip 0 < Re(s) < 1, shaded ----
        strip_corners = [
            left_plane.c2p(0.0, 0.0),
            left_plane.c2p(1.0, 0.0),
            left_plane.c2p(1.0, 30.0),
            left_plane.c2p(0.0, 30.0),
        ]
        strip = Polygon(*strip_corners, fill_color=BLUE, fill_opacity=0.18, stroke_width=0)

        strip_label = Text("0 < Re(s) < 1", color=BLUE_B)
        strip_label.scale(0.3)
        strip_label.move_to(left_plane.c2p(0.5, 28.5))

        # ---- critical line Re(s) = 1/2, dashed gold ----
        crit_start = left_plane.c2p(0.5, 0.0)
        crit_end = left_plane.c2p(0.5, 30.0)
        critical_line = DashedLine(crit_start, crit_end, color=GOLD, stroke_width=4, dash_length=0.12)

        crit_tag = Text("Re(s) = 1/2", color=GOLD)
        crit_tag.scale(0.3)
        crit_tag.next_to(left_plane.c2p(0.5, 26.0), RIGHT, buff=0.15)

        self.play(FadeIn(strip), run_time=0.8)
        self.play(ShowCreation(critical_line), FadeIn(strip_label), FadeIn(crit_tag), run_time=1.2)

        # ---- key equation (Text version, no LaTeX needed) ----
        equation = Text("zeta(s) = sum n^(-s) = prod_p (1 - p^(-s))^(-1)", color=YELLOW)
        equation.scale(0.32)
        equation.to_edge(DOWN, buff=0.3)

        sigma_note = Text(f"sigma = {SIGMA}  (change SIGMA in code to try 0.8)", color=GREY)
        sigma_note.scale(0.28)
        sigma_note.next_to(equation, UP, buff=0.12)

        self.play(FadeIn(equation), FadeIn(sigma_note), run_time=1.0)
        self.wait(0.5)

        # ---- precompute zeta path ----
        t_vals = np.linspace(T_START, T_END, N_SAMPLES)
        z_vals = zeta_list(SIGMA, t_vals)

        s_pts = [left_plane.c2p(SIGMA, float(t)) for t in t_vals]
        z_pts = [right_plane.c2p(float(z.real), float(z.imag)) for z in z_vals]

        s_track = VMobject()
        s_track.set_points_as_corners(s_pts)
        s_track.set_stroke(color=TEAL, width=5, opacity=0.9)

        z_track = VMobject()
        z_track.set_points_as_corners(z_pts)
        z_track.set_stroke(color=TEAL, width=4, opacity=0.9)

        # origin marker on zeta-plane
        origin = Dot(point=right_plane.c2p(0, 0), radius=0.07, color=RED)
        origin_tag = Text("0", color=RED)
        origin_tag.scale(0.3)
        origin_tag.next_to(origin, DR, buff=0.08)

        s_dot = Dot(point=s_pts[0], radius=0.1, color=TEAL)
        z_dot = Dot(point=z_pts[0], radius=0.1, color=TEAL)

        self.play(FadeIn(origin), FadeIn(origin_tag), FadeIn(s_dot), FadeIn(z_dot), run_time=0.8)

        # ---- sweep up the critical line, mapping s -> zeta(s) ----
        self.play(
            MoveAlongPath(s_dot, s_track),
            MoveAlongPath(z_dot, z_track),
            ShowCreation(s_track),
            ShowCreation(z_track),
            run_time=9.0,
            rate_func=linear,
        )

        # ---- highlight non-trivial zeros ----
        for i, tz in enumerate(KNOWN_ZEROS, start=1):
            # nearest precomputed index
            idx = int(np.argmin(np.abs(t_vals - tz)))
            s_pos = s_pts[idx]
            z_pos = z_pts[idx]

            # glowing dot on zeta-plane: halo + core
            halo = Dot(point=z_pos, radius=0.22, color=YELLOW, fill_opacity=0.35, stroke_width=0)
            core = Dot(point=z_pos, radius=0.1, color=YELLOW)
            s_mark = Dot(point=s_pos, radius=0.11, color=YELLOW)

            lab = Text(f"t{i} ~ {tz:.2f}", color=YELLOW)
            lab.scale(0.3)
            lab.next_to(z_pos, UR, buff=0.12)
            # keep label inside frame
            if i == 3:
                lab.next_to(z_pos, UP, buff=0.12)

            s_lab = Text(f"t{i}", color=YELLOW)
            s_lab.scale(0.32)
            s_lab.next_to(s_pos, LEFT, buff=0.12)

            self.play(FadeIn(halo), FadeIn(core), FadeIn(s_mark), FadeIn(lab), FadeIn(s_lab), run_time=0.7)

        self.wait(0.8)

        # ---- summary callout ----
        box = Rectangle(width=5.6, height=1.0, fill_color="#0f172a", fill_opacity=0.92, stroke_color=GOLD, stroke_width=3)
        box.to_edge(DOWN, buff=0.25)
        line1 = Text("All non-trivial zeros are conjectured", color=WHITE)
        line1.scale(0.34)
        line2 = Text("to lie on Re(s) = 1/2", color=GOLD)
        line2.scale(0.38)
        line1.move_to(box.get_center() + UP * 0.22)
        line2.move_to(box.get_center() + DOWN * 0.22)
        callout = VGroup(box, line1, line2)

        # fade the long equation to make room, then show callout
        self.play(FadeOut(equation), FadeOut(sigma_note), run_time=0.6)
        self.play(FadeIn(callout, shift=UP * 0.2), run_time=1.0)
        self.wait(2.0)

from manim import *


def make_cloud(scale=1.0):
    parts = VGroup(
        Ellipse(width=1.2, height=0.6, fill_opacity=1, fill_color=WHITE, stroke_width=0),
        Ellipse(width=0.8, height=0.5, fill_opacity=1, fill_color=WHITE, stroke_width=0).shift(UP * 0.25 + LEFT * 0.4),
        Ellipse(width=0.9, height=0.55, fill_opacity=1, fill_color=WHITE, stroke_width=0).shift(UP * 0.22 + RIGHT * 0.4),
    )
    parts.scale(scale)
    return parts


def make_airplane():
    # Fuselage - side view, pointing to the right
    body = RoundedRectangle(
        width=3.4, height=0.7, corner_radius=0.35,
        fill_color=WHITE, fill_opacity=1, stroke_color=GRAY_D, stroke_width=4,
    )

    # Nose cone
    nose = Polygon(
        [1.7, -0.25, 0], [2.25, 0.05, 0], [1.7, 0.3, 0],
        fill_color=RED, fill_opacity=1, stroke_width=0,
    )

    # Cockpit windows
    cockpit = Polygon(
        [1.35, 0.15, 0], [1.7, 0.15, 0], [1.55, 0.34, 0], [1.3, 0.34, 0],
        fill_color="#1e3a8a", fill_opacity=1, stroke_width=0,
    )
    windows = VGroup(*[
        Circle(radius=0.09, fill_color="#38bdf8", fill_opacity=1, stroke_width=2, stroke_color=GRAY_D).move_to([-0.5 + i * 0.35, 0.1, 0])
        for i in range(5)
    ])

    # Tail fin (vertical stabilizer)
    tail_fin = Polygon(
        [-1.7, 0.3, 0], [-1.1, 0.3, 0], [-1.35, 1.35, 0], [-1.75, 1.35, 0],
        fill_color=RED, fill_opacity=1, stroke_color=GRAY_D, stroke_width=3,
    )
    tail_logo = Circle(radius=0.16, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to([-1.55, 0.9, 0])

    # Main wing (side view - pointing down/back) + rear wing
    main_wing = Polygon(
        [-0.1, 0.1, 0], [0.5, 0.1, 0], [-0.25, -1.0, 0], [-0.65, -1.0, 0],
        fill_color="#cbd5e1", fill_opacity=1, stroke_color=GRAY_D, stroke_width=3,
    )
    rear_wing = Polygon(
        [-1.7, 0.1, 0], [-1.2, 0.1, 0], [-1.65, -0.45, 0], [-1.9, -0.45, 0],
        fill_color="#94a3b8", fill_opacity=1, stroke_color=GRAY_D, stroke_width=3,
    )

    # Wheels
    strut1 = Line([-0.6, -0.35, 0], [-0.6, -0.7, 0], stroke_width=6, stroke_color=GRAY_D)
    strut2 = Line([1.0, -0.35, 0], [1.0, -0.7, 0], stroke_width=6, stroke_color=GRAY_D)
    wheel1 = Circle(radius=0.16, fill_color="#111111", fill_opacity=1, stroke_width=0).move_to([-0.6, -0.85, 0])
    wheel2 = Circle(radius=0.16, fill_color="#111111", fill_opacity=1, stroke_width=0).move_to([1.0, -0.85, 0])

    wheels = VGroup(strut1, strut2, wheel1, wheel2)
    plane_body = VGroup(main_wing, rear_wing, body, nose, cockpit, windows, tail_fin, tail_logo)
    plane = VGroup(plane_body, wheels)
    return plane, wheels


class AirplaneTakeoff(Scene):
    def construct(self):
        self.camera.background_color = "#87CEEB"

        # Sun
        sun = Circle(radius=0.5, fill_color=YELLOW, fill_opacity=1, stroke_width=0).to_corner(UR, buff=0.6)

        # Clouds
        cloud1 = make_cloud(1.0).move_to([-4, 2.5, 0])
        cloud2 = make_cloud(0.7).move_to([1, 3.0, 0])
        cloud3 = make_cloud(1.3).move_to([5, 2.0, 0])

        # Ground + runway
        grass = Rectangle(width=15, height=1.6, fill_color="#22c55e", fill_opacity=1, stroke_width=0)
        grass.move_to([0, -3.4, 0])

        runway = Rectangle(width=14, height=0.7, fill_color="#374151", fill_opacity=1, stroke_width=0)
        runway.move_to([0, -2.4, 0])

        dashes = VGroup(*[
            Rectangle(width=0.6, height=0.08, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to([x, -2.4, 0])
            for x in np.arange(-6.5, 7.0, 1.3)
        ])

        tower = VGroup(
            Rectangle(width=0.5, height=1.6, fill_color="#9ca3af", fill_opacity=1, stroke_width=2, stroke_color=GRAY_D),
            Rectangle(width=0.9, height=0.5, fill_color="#1f2937", fill_opacity=1, stroke_width=2, stroke_color=GRAY_D).shift(UP * 1.0),
        ).move_to([-5.8, -1.3, 0])

        title = Text("Flight 101 - Ready for Takeoff", font_size=36, color=WHITE, stroke_width=1, stroke_color="#1e3a8a")
        title.to_edge(UP, buff=0.3)

        plane, wheels = make_airplane()
        plane.scale(0.9)
        plane.move_to([-4.5, -1.5, 0])

        self.add(sun, cloud1, cloud2, cloud3, grass, runway, dashes, tower, plane, title)

        self.play(FadeIn(title, shift=DOWN * 0.2), run_time=1)
        self.play(cloud1.animate.shift(RIGHT * 0.6), cloud3.animate.shift(LEFT * 0.6), run_time=1)

        # Taxi: slow move forward
        self.play(plane.animate.shift(RIGHT * 2.0), run_time=1.8, rate_func=linear)

        # Accelerate: runway dashes rush past
        self.play(
            plane.animate.shift(RIGHT * 2.5),
            dashes.animate.shift(LEFT * 3.0),
            cloud1.animate.shift(LEFT * 2.0),
            cloud2.animate.shift(LEFT * 2.5),
            cloud3.animate.shift(LEFT * 3.0),
            run_time=1.6, rate_func=rush_into,
        )

        # Rotation - nose up
        self.play(Rotate(plane, angle=18 * DEGREES, about_point=plane.get_center()), run_time=0.7)

        # Liftoff path
        takeoff_path = VMobject()
        start = plane.get_center()
        takeoff_path.set_points_as_corners([
            start,
            start + RIGHT * 1.5 + UP * 0.4,
            start + RIGHT * 3.0 + UP * 1.5,
            start + RIGHT * 5.5 + UP * 3.5,
        ])
        # smooth it
        takeoff_path.make_smooth()

        self.play(
            MoveAlongPath(plane, takeoff_path),
            dashes.animate.shift(LEFT * 2.0),
            cloud1.animate.shift(LEFT * 3.0),
            cloud2.animate.shift(LEFT * 3.5),
            FadeOut(wheels),
            FadeOut(title),
            run_time=2.2, rate_func=smooth,
        )

        # Climb away + new clouds drift in
        cloud4 = make_cloud(0.9).move_to([7, 1.0, 0])
        self.add(cloud4)
        bye = Text("Bon Voyage!", font_size=48, color=WHITE)
        bye.to_edge(UP, buff=0.5)

        self.play(
            plane.animate.shift(RIGHT * 4.5 + UP * 2.0),
            cloud4.animate.shift(LEFT * 6.0),
            cloud2.animate.shift(LEFT * 4.0),
            FadeIn(bye, shift=DOWN * 0.3),
            run_time=2.0, rate_func=linear,
        )
        self.wait(1.2)

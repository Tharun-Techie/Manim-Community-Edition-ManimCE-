from manimlib import *


class GLTest(Scene):
    def construct(self):
        sq = Square()
        circ = Circle(color=RED)
        self.play(ShowCreation(sq))
        self.wait(0.5)
        self.play(Transform(sq, circ))
        self.wait(0.5)

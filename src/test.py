from variable_val import VariableVal

from manim import *
from manim_slides import Slide

class TestVariableVal(Slide):
    def construct(self):
        square = Square()

        self.add(square)

        self.play(
            square.animate.shift(2 * RIGHT)
        )

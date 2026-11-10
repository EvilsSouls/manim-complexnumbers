from manim import *
from manim_slides import Slide
import MF_Tools as mft

from utils import Combine
from variable_val import VariableVal


class ComplexNumbersScene(Slide):
    def setup(self) -> None:
        self.TEX_LOC = UP * 3

    def next_slide(self, *args, **kwargs):
        """Somewhat hacky fix, where sometimes the last frame does not get rendered when presenting"""
        self.wait(0.001)
        super().next_slide(*args, **kwargs)

    def construct(self) -> None:
        self.start_skip_animations()
        self.next_slide("Welche Zahl quadriert ergibt -1? 'Keine Lösung'")

        self.current_environment = (
            MathTex(r"\mathbb{R}", font_size=65)
            .set_color(YELLOW)
            .to_corner(UL, buff=0.25)
        )
        self.variable_val = VariableVal(self.TEX_LOC, r"x", "^2", r"-1").set_z_index(10)
        self.play(
            FadeIn(self.current_environment, self.variable_val),
        )

        apparent_contradiction_anim = self.variable_val.return_translate_animation(
            new_lhs_prt1="x",
            new_lhs_prt2="",
            new_rhs_prt1=r"\sqrt{",
            new_rhs_prt2="-1}",
            new_rhs_prt1_color=RED,
            new_rhs_prt2_color=RED,
            custom_transform_target=[("L2", "R1", {"path_arc": -np.pi}), ("R1", "R2")],
        )

        self.play(apparent_contradiction_anim)

        self.next_slide()

        introduce_imaginary_numbers_anim = self.variable_val.return_translate_animation(
            new_lhs_prt1="i",
            new_rhs_prt1_color=WHITE,
            new_rhs_prt2_color=WHITE,
            combine_rhs=False,
        )
        new_environment = (
            MathTex(r"\mathbb{C}", font_size=65)
            .set_color(YELLOW)
            .to_corner(UL, buff=0.25)
        )

        self.play(
            introduce_imaginary_numbers_anim,
            # Idea and Implementation of Transformation Animation provided by @nmbj on Discord
            self.current_environment.animate(remover=True, run_time=0.75).scale(
                (1, 0, 1), about_edge=UP
            ),
            new_environment.save_state()
            .scale((1, 0, 1), about_edge=DOWN)
            .animate(introducer=True, run_time=1 * 0.75)
            .restore(),
        )
        self.current_environment = new_environment

        self.next_slide()

        def get_latex_align_environment(raw_parts: tuple):
            final_align_env = f"{raw_parts[0]}"

            for current_part in raw_parts[1:]:
                final_align_env += f"&= {current_part} \\\\"

            return final_align_env

        summand_1_a = 1
        summand_1_b = 2

        summand_2_a = 3
        summand_2_b = 1

        result_a = summand_1_a + summand_2_a
        result_b = summand_1_b + summand_2_b

        raw_equations = [
            (r"\sqrt{-4}", r"\sqrt{-1}\sqrt{4}", "2i"),
            (r"\sqrt{-2}", r"\sqrt{2}i"),
            (r"\sqrt{-8}", r"\sqrt{2}\sqrt{-4}", r"2i\sqrt{2}"),
            (
                f"{summand_1_a} + \\sqrt{{-{summand_1_b**2}}}",
                f"{summand_1_a} + {summand_1_b}i",
            ),
        ]

        self.play(self.variable_val.animate.scale(0.8).to_corner(UR, buff=0.25))

        equations_mobj = VGroup(
            *(
                MathTex(
                    *[
                        current_equation[0],
                        *(
                            f"{{{{&=}}}} {current_equation_part} \\\\"
                            for current_equation_part in current_equation[1:]
                        ),
                    ],
                    font_size=60,
                )
                for current_equation in raw_equations
            )
        ).arrange_in_grid(2, 2, 1.25, UL)

        for current_equation in equations_mobj:
            for current_equation_part, current_equal_mark in zip(
                current_equation.submobjects[::2], current_equation.submobjects[1::2]
            ):
                self.play(
                    AnimationGroup(
                        Write(current_equation_part),
                        Write(current_equal_mark),
                        lag_ratio=0.5,
                    )
                )
                self.next_slide()

            # The last equation mobj needs to be handled separately, since it does not have a corresponding equal mark
            self.play(Write(current_equation.submobjects[-1]))
            self.next_slide()

        self.next_slide(
            notes="Kann nicht weiter vereinfacht werden -> Wird Komplexe Zahl genannt\nInteressante Dinge machen"
        )

        self.play(
            FadeOut(equations_mobj[: len(equations_mobj) - 1]),
            FadeOut(equations_mobj[-1][: len(equations_mobj[-1]) - 1]),
            equations_mobj[-1][-1].animate.scale(1.75).move_to(ORIGIN),
            run_time=1.5,
        )

        self.next_slide()

        complex_number_sum = MathTex(
            "(",
            raw_equations[-1][-1],
            ")",
            "+",
            f"({summand_2_a} + {summand_2_b}i)",
            "=",
        ).scale(1.5)
        complex_number_sum.shift(
            ORIGIN - complex_number_sum.submobjects[-1].get_center()
        )

        self.play(
            AnimationGroup(
                ReplacementTransform(equations_mobj[-1][-1], complex_number_sum[1]),
                AnimationGroup(
                    Write(complex_number_sum[0]), Write(complex_number_sum[2:])
                ),
                lag_ratio=1,
            ),
            run_time=2.25,
        )

        self.add(complex_number_sum)

        self.next_slide(
            notes="Können es wie eine normale Variabel verwenden \n Scheinbar uninteressant. Doch wenn man es visuell darstellt?"
        )

        complex_number_sum_result = (
            MathTex(
                f"({raw_equations[-1][-1]})",
                "+",
                f"({summand_2_a} + {summand_2_b}i)",
                "=",
                f"{result_a} + {result_b}i",
            )
            .scale(1.5)
            .set_z_index(5)
        )
        complex_number_sum_result.shift(
            ORIGIN - complex_number_sum_result[-2].get_center()
        )

        self.play(Write(complex_number_sum_result[-1]), run_time=1.25)
        self.remove(complex_number_sum_result[-1])
        self.replace(complex_number_sum, complex_number_sum_result)

        self.next_slide("")

        self.complex_plane = ComplexPlane(
            background_line_style={"fill_opacity": 0.5, "stroke_opacity": 0.5},
            axis_config={"font_size": 30},
        ).add_coordinates()

        self.play(
            AnimationGroup(
                complex_number_sum_result.animate.scale(2 / 3).to_corner(DR),
                Write(self.complex_plane),
                lag_ratio=0.8,
            ),
            run_time=3,
        )

        self.next_slide()

        first_summand = self.complex_plane.n2p(complex(summand_1_a, summand_1_b))
        helper_horiz_line = self.complex_plane.get_horizontal_line(
            first_summand, color=RED
        ).shift(self.complex_plane.n2p(complex(0, -summand_1_b)))
        helper_horiz_line_label = MathTex(
            f"{summand_1_a}", color=RED, font_size=30
        ).next_to(helper_horiz_line, DOWN, buff=0.1)
        helper_vert_line = self.complex_plane.get_vertical_line(
            first_summand, color=RED
        )
        helper_vert_line_label = MathTex(
            f"{summand_1_b}i", color=RED, font_size=30
        ).next_to(helper_vert_line, RIGHT, buff=0.1)
        first_summand_vec = Vector(
            [summand_1_a, summand_1_b], color=RED, stroke_width=3
        )
        first_summand_vec_label = MathTex(
            f"{summand_1_a} + {summand_1_b}i", color=RED, font_size=30
        ).next_to(first_summand_vec, UR, 0.1)

        self.play(
            complex_number_sum_result[0][1]
            .animate(run_time=0.5, rate_func=linear)
            .set_color(RED)
            .scale(1.7),
            Create(helper_horiz_line),
        )

        self.play(
            complex_number_sum_result[0][1]
            .animate(run_time=0.5, rate_func=linear)
            .scale(1 / 1.7),
            Write(helper_horiz_line_label),
        )

        self.next_slide()

        self.play(
            complex_number_sum_result[0][3:5]
            .animate(run_time=0.5, rate_func=linear)
            .set_color(RED)
            .scale(1.7),
            Create(helper_vert_line),
        )

        self.play(
            complex_number_sum_result[0][3:5]
            .animate(run_time=0.5, rate_func=linear)
            .scale(1 / 1.7),
            Write(helper_vert_line_label),
        )

        self.next_slide()

        self.play(GrowArrow(first_summand_vec), Write(first_summand_vec_label))

        self.next_slide()

        second_summand = self.complex_plane.n2p(complex(summand_2_a, summand_2_b))
        helper_horiz_line_2 = self.complex_plane.get_horizontal_line(
            second_summand, color=GREEN
        ).shift(self.complex_plane.n2p(complex(0, -summand_2_b)))
        helper_horiz_line_label_2 = MathTex(
            f"{summand_2_a}", color=GREEN, font_size=30
        ).next_to(helper_horiz_line_2, DOWN, buff=0.1)
        helper_vert_line_2 = self.complex_plane.get_vertical_line(
            second_summand, color=GREEN
        )
        helper_vert_line_label_2 = MathTex(
            f"{summand_2_b}i", color=GREEN, font_size=30
        ).next_to(helper_vert_line_2, RIGHT, buff=0.1)
        second_summand_vec = Vector(
            [summand_2_a, summand_2_b], color=GREEN, stroke_width=3
        )
        second_summand_vec_label = MathTex(
            f"{summand_2_a} + {summand_2_b}i", color=GREEN, font_size=30
        ).next_to(second_summand_vec, UR, 0.1)

        self.play(
            complex_number_sum_result[2][1]
            .animate(run_time=0.5, rate_func=linear)
            .set_color(GREEN)
            .scale(1.7),
            Create(helper_horiz_line_2),
        )

        self.play(
            complex_number_sum_result[2][1]
            .animate(run_time=0.5, rate_func=linear)
            .scale(1 / 1.7),
            Write(helper_horiz_line_label_2),
        )

        self.next_slide()

        self.play(
            complex_number_sum_result[2][3:5]
            .animate(run_time=0.5, rate_func=linear)
            .set_color(GREEN)
            .scale(1.7),
            Create(helper_vert_line_2),
        )

        self.play(
            complex_number_sum_result[2][3:5]
            .animate(run_time=0.5, rate_func=linear)
            .scale(1 / 1.7),
            Write(helper_vert_line_label_2),
        )

        self.next_slide()

        self.play(GrowArrow(second_summand_vec), Write(second_summand_vec_label))

        self.next_slide()

        result = self.complex_plane.n2p(complex(result_a, result_b))
        result_vec = Vector([result_a, result_b], color=YELLOW, stroke_width=3)
        result_vec_label = MathTex(
            f"{result_a} + {result_b}i", color=YELLOW, font_size=30
        ).next_to(result_vec, UR, 0.1)

        self.play(
            complex_number_sum_result[4][0]
            .animate(run_time=0.5, rate_func=linear)
            .set_color(YELLOW)
            .scale(1.7),
            VGroup(helper_horiz_line_2, helper_horiz_line_label_2).animate.shift(
                RIGHT * summand_1_a
            ),
        )

        self.play(
            complex_number_sum_result[4][0]
            .animate(run_time=0.5, rate_func=linear)
            .scale(1 / 1.7),
        )

        self.next_slide()

        self.play(
            complex_number_sum_result[4][2:4]
            .animate(run_time=0.5, rate_func=linear)
            .set_color(YELLOW)
            .scale(1.7),
            VGroup(helper_vert_line_2, helper_vert_line_label_2).animate.shift(
                summand_1_b * UP + summand_1_a * RIGHT
            ),
            VGroup(helper_vert_line, helper_vert_line_label).animate.shift(
                RIGHT * summand_2_a
            ),
        )

        self.play(
            complex_number_sum_result[4][2:4]
            .animate(run_time=0.5, rate_func=linear)
            .scale(1 / 1.7),
        )

        self.next_slide()

        self.play(GrowArrow(result_vec), Write(result_vec_label))

        self.next_slide()

        self.play(
            VGroup(first_summand_vec, first_summand_vec_label)
            .animate(run_time=2)
            .shift(summand_2_a * RIGHT + summand_2_b * UP)
        )

        self.next_slide()

        self.play(
            FadeOut(
                first_summand_vec,
                first_summand_vec_label,
                second_summand_vec,
                second_summand_vec_label,
                result_vec,
                result_vec_label,
                complex_number_sum_result,
                helper_vert_line,
                helper_vert_line_label,
                helper_vert_line_2,
                helper_vert_line_label_2,
                helper_horiz_line,
                helper_horiz_line_label,
                helper_horiz_line_2,
                helper_horiz_line_label_2,
            ),
            run_time=1.5,
        )

        # --------------------
        # End of mess
        # --------------------

        self.stop_skip_animations()
        self.next_slide(
            "Allgemein sieht man, dass algebraisch, einfach der reele Teil und der imaginäre Teil jeweils zusammenaddiert wird. \n Visuell, verschiebt sich der eine Vektor entlang des anderen"
        )

        general_definition = MathTex(
            r"z_1 &= a_1 + ib_1 \\",
            r"z_2 &= a_2 + ib_2 \\",
            r"z_3 &= z_1 + z_2 \\ &= a_1 + a_2 + i(b_1 + b_2)",
            font_size=40,
        ).to_corner(DL)
        general_definition[0].set_color(RED)
        general_definition[1].set_color(GREEN)
        general_definition[2].set_color(YELLOW)

        self.play(Write(general_definition))

        CONST_FACTOR = 2 / 3

        a_1 = mft.VT(3 * CONST_FACTOR)
        b_1 = mft.VT(1 * CONST_FACTOR)

        a_2 = mft.VT(2 * CONST_FACTOR)
        b_2 = mft.VT(3 * CONST_FACTOR)

        vec_1 = always_redraw(
            lambda: Vector(
                self.complex_plane.n2p(complex(~a_1, ~b_1)), color=RED, stroke_width=3
            )
        )
        vec_1_label = MathTex("z_1", color=RED, font_size=40).add_updater(
            lambda mobj: mobj.next_to(vec_1.get_end(), vec_1.get_unit_vector(), 0.1),
            call_updater=True,
        )
        shifted_vec_1 = always_redraw(
            lambda: Vector(
                self.complex_plane.n2p(complex(~a_1, ~b_1)),
                color=RED,
                fill_opacity=0.5,
                stroke_opacity=0.5,
                stroke_width=3,
                tip_shape=lambda *args, **kwargs: ArrowTriangleFilledTip(
                    0.5, *args, **kwargs
                ),
            ).shift(~a_2 * RIGHT + ~b_2 * UP)
        )

        vec_2 = always_redraw(
            lambda: Vector(
                self.complex_plane.n2p(complex(~a_2, ~b_2)), color=GREEN, stroke_width=3
            )
        )
        vec_2_label = MathTex("z_2", color=GREEN, font_size=40).add_updater(
            lambda mobj: mobj.next_to(vec_2.get_end(), vec_2.get_unit_vector(), 0.1),
            call_updater=True,
        )

        result_vec = always_redraw(
            lambda: Vector(
                self.complex_plane.n2p(complex(~a_1 + ~a_2, ~b_1 + ~b_2)),
                color=YELLOW,
                stroke_width=3,
            )
        )
        result_vec_label = MathTex("z_3", color=YELLOW, font_size=40).add_updater(
            lambda mobj: mobj.next_to(
                result_vec.get_end(), result_vec.get_unit_vector(), 0.1
            ),
            call_updater=True,
        )

        # summand_1a_helper = always_redraw(lambda: DashedLine(self.complex_plane.n2p(complex(~a_2,0)), self.complex_plane.n2p(complex(~a_1 + ~a_2,0)), color=RED, stroke_width=2))
        # summand_1a_helper_label = always_redraw(lambda: MathTex("a_1", color=RED, font_size=30).next_to(summand_1a_helper, UP))
        # summand_1b_helper = always_redraw(lambda: DashedLine(self.complex_plane.n2p(complex(~a_2 + ~a_2,~b_2)), self.complex_plane.n2p(complex(~a_1 + ~a_2,~a_2 + ~b_2)), color=RED, stroke_width=2))
        # summand_1b_helper_label = always_redraw(lambda: MathTex("b_1", color=RED, font_size=30).next_to(summand_1b_helper, UP))
        #
        # summand_2a_helper = always_redraw(lambda: DashedLine(self.complex_plane.n2p(complex(0,0)), self.complex_plane.n2p(complex(~a_2,0)), color=GREEN, stroke_width=2))
        # summand_2a_helper_label = always_redraw(lambda: MathTex("a_2", color=GREEN, font_size=30).next_to(summand_2a_helper, UP))
        # summand_2b_helper = always_redraw(lambda: DashedLine(self.complex_plane.n2p(complex(~a_1 + ~a_2,0)), self.complex_plane.n2p(complex(~a_1 + ~a_2,~b_2)), color=GREEN, stroke_width=2))
        # summand_2b_helper_label = always_redraw(lambda: MathTex("b_2", color=GREEN, font_size=30).next_to(summand_2b_helper, UP))

        self.play(
            GrowFromPoint(vec_1, ORIGIN),
            Write(vec_1_label),
            GrowFromPoint(vec_2, ORIGIN),
            Write(vec_2_label),
        )

        self.next_slide()

        temp_copy = vec_1.copy()
        self.add(temp_copy)

        self.play(
            ReplacementTransform(temp_copy, shifted_vec_1),
        )

        self.next_slide()

        self.play(
            GrowFromPoint(result_vec, ORIGIN),
            Write(result_vec_label),
            # AnimationGroup(
            #     AnimationGroup(GrowFromPoint(summand_2a_helper, summand_2a_helper.get_start()), Write(summand_2a_helper_label)),
            #     AnimationGroup(GrowFromPoint(summand_2b_helper, summand_2b_helper.get_start()), Write(summand_2b_helper_label)),
            #     AnimationGroup(GrowFromPoint(summand_1a_helper, summand_1a_helper.get_start()), Write(summand_1a_helper_label)),
            #     AnimationGroup(GrowFromPoint(summand_1b_helper, summand_1b_helper.get_start()), Write(summand_1b_helper_label)),
            #     lag_ratio=1
            # ),
            # run_time=2
        )

        self.next_slide()

        self.play(
            a_1 @ (-1 * CONST_FACTOR),
            b_1 @ (4 * CONST_FACTOR),
            a_2 @ (3 * CONST_FACTOR),
            b_2 @ (0 * CONST_FACTOR),
        )

        self.next_slide()

        self.play(
            a_1 @ (-2 * CONST_FACTOR),
            b_1 @ (-4 * CONST_FACTOR),
            a_2 @ (6 * CONST_FACTOR),
            b_2 @ (3 * CONST_FACTOR),
        )

        self.next_slide()

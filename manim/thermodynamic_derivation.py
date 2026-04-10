"""
§3 熱力学的恒等式の導出アニメーション

dU = TdS - PdV から出発し、マクスウェルの関係式を経て
(∂U/∂V)_T = T(∂P/∂T)_V - P を導く。

使い方:
    manim -pql manim/thermodynamic_derivation.py ThermodynamicDerivation
    manim -pqh manim/thermodynamic_derivation.py ThermodynamicDerivation
"""

from manim import (
    Scene,
    MathTex,
    Text,
    VGroup,
    FadeIn,
    FadeOut,
    Write,
    ReplacementTransform,
    Indicate,
    SurroundingRectangle,
    Create,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    WHITE,
    YELLOW,
    RED,
    BLUE,
    GREEN,
    config,
)

config.background_color = "#1a1a2e"


class ThermodynamicDerivation(Scene):
    def construct(self):
        # =============================================
        # Step 1: 熱力学第一法則
        # =============================================
        step1_label = Text(
            "Step 1: 熱力学第一法則 / First Law",
            font_size=22, color=BLUE,
        )
        step1_label.to_edge(UP, buff=0.5).to_edge(LEFT, buff=1.0)

        eq1 = MathTex(
            r"dU", r"=", r"T", r"dS", r"-", r"P", r"dV",
            font_size=48,
        )
        eq1.next_to(step1_label, DOWN, buff=0.6)
        eq1.set_color_by_tex("T", RED)
        eq1.set_color_by_tex("P", GREEN)

        note1 = Text(
            "エネルギー = 熱 − 仕事\nEnergy = Heat − Work",
            font_size=18, color=WHITE,
        )
        note1.next_to(eq1, DOWN, buff=0.5)

        self.play(Write(step1_label))
        self.play(Write(eq1), run_time=1.5)
        self.play(FadeIn(note1))
        self.wait(2)

        # =============================================
        # Step 2: T一定で V について偏微分
        # =============================================
        self.play(FadeOut(note1))

        step2_label = Text(
            "Step 2: T 一定で V で偏微分 / Differentiate at const. T",
            font_size=22, color=BLUE,
        )
        step2_label.move_to(step1_label.get_center())

        eq2 = MathTex(
            r"\left(\frac{\partial U}{\partial V}\right)_T",
            r"=",
            r"T",
            r"\left(\frac{\partial S}{\partial V}\right)_T",
            r"-",
            r"P",
            font_size=44,
        )
        eq2.next_to(step2_label, DOWN, buff=0.6)
        eq2.set_color_by_tex("T", RED)
        eq2.set_color_by_tex("P", GREEN)

        note2 = Text(
            "両辺を V で偏微分（T を固定）\nPartial derivative w.r.t. V at constant T",
            font_size=18, color=WHITE,
        )
        note2.next_to(eq2, DOWN, buff=0.5)

        self.play(
            FadeOut(step1_label), FadeIn(step2_label),
            ReplacementTransform(eq1, eq2),
            run_time=1.5,
        )
        self.play(FadeIn(note2))
        self.wait(2)

        # =============================================
        # Step 3: マクスウェルの関係式を導入
        # =============================================
        self.play(FadeOut(note2))

        step3_label = Text(
            "Step 3: マクスウェルの関係式 / Maxwell Relation",
            font_size=22, color=BLUE,
        )
        step3_label.move_to(step2_label.get_center())

        # ヘルムホルツ自由エネルギーから導かれるマクスウェル関係式
        maxwell_from = Text(
            "ヘルムホルツ自由エネルギー F = U − TS より\nFrom Helmholtz free energy F = U − TS:",
            font_size=18, color=WHITE,
        )
        maxwell_from.next_to(step3_label, DOWN, buff=0.5)

        df_eq = MathTex(
            r"dF = -SdT - PdV",
            font_size=36, color=WHITE,
        )
        df_eq.next_to(maxwell_from, DOWN, buff=0.4)

        maxwell_eq = MathTex(
            r"\left(\frac{\partial S}{\partial V}\right)_T",
            r"=",
            r"\left(\frac{\partial P}{\partial T}\right)_V",
            font_size=44,
        )
        maxwell_eq.next_to(df_eq, DOWN, buff=0.5)

        maxwell_box = SurroundingRectangle(
            maxwell_eq, color=YELLOW, buff=0.2, stroke_width=2,
        )

        maxwell_note = Text(
            "∂²F/∂T∂V = ∂²F/∂V∂T（混合偏微分の交換）\nEquality of mixed partial derivatives",
            font_size=16, color=YELLOW,
        )
        maxwell_note.next_to(maxwell_box, DOWN, buff=0.3)

        self.play(
            FadeOut(step2_label), FadeIn(step3_label),
            run_time=0.8,
        )
        # eq2 を上に移動
        self.play(eq2.animate.scale(0.7).to_edge(UP, buff=0.4).to_edge(RIGHT, buff=0.8))
        eq2_box = SurroundingRectangle(eq2, color=WHITE, buff=0.15, stroke_width=1)
        self.play(Create(eq2_box), run_time=0.5)

        self.play(FadeIn(maxwell_from), run_time=0.8)
        self.play(Write(df_eq), run_time=1.0)
        self.play(Write(maxwell_eq), run_time=1.5)
        self.play(Create(maxwell_box))
        self.play(FadeIn(maxwell_note))
        self.wait(2)

        # =============================================
        # Step 4: 代入して最終結果
        # =============================================
        step4_label = Text(
            "Step 4: 代入 / Substitution",
            font_size=22, color=BLUE,
        )
        step4_label.move_to(step3_label.get_center())

        # (∂S/∂V)_T の部分をハイライト
        self.play(
            Indicate(maxwell_eq[0], color=YELLOW, scale_factor=1.2),
            run_time=1.0,
        )

        self.play(
            FadeOut(step3_label), FadeIn(step4_label),
            FadeOut(maxwell_from), FadeOut(df_eq),
            FadeOut(maxwell_note),
            run_time=0.8,
        )

        # マクスウェル関係式を上に移動
        self.play(
            VGroup(maxwell_eq, maxwell_box).animate.scale(0.7).next_to(
                eq2_box, DOWN, buff=0.3, aligned_edge=RIGHT,
            ),
            run_time=0.8,
        )

        # 最終結果
        result = MathTex(
            r"\left(\frac{\partial U}{\partial V}\right)_T",
            r"=",
            r"T",
            r"\left(\frac{\partial P}{\partial T}\right)_V",
            r"-",
            r"P",
            font_size=48,
        )
        result.move_to(DOWN * 0.3)
        result.set_color_by_tex("T", RED)
        result.set_color_by_tex("P", GREEN)

        result_box = SurroundingRectangle(
            result, color=YELLOW, buff=0.25, stroke_width=3,
        )

        result_note = Text(
            "熱力学的状態方程式\nThermodynamic equation of state",
            font_size=20, color=YELLOW,
        )
        result_note.next_to(result_box, DOWN, buff=0.4)

        self.play(Write(result), run_time=2.0)
        self.play(Create(result_box))
        self.play(FadeIn(result_note))

        application = Text(
            "→ P さえ分かれば U の温度依存性が決まる\n→ Knowing P determines how U depends on T",
            font_size=18, color=WHITE,
        )
        application.next_to(result_note, DOWN, buff=0.4)
        self.play(FadeIn(application))
        self.wait(2)

        # 一旦整理して次のステップへ
        self.play(FadeOut(VGroup(
            step4_label,
            eq2, eq2_box,
            maxwell_eq, maxwell_box,
            result_note, application,
        )))
        # result と result_box は残す → 上に移動
        self.play(
            VGroup(result, result_box).animate.scale(0.75).to_edge(UP, buff=0.5),
            run_time=0.8,
        )

        # =============================================
        # Step 5: U = uV, P = u/3 を代入
        # =============================================
        step5_label = Text(
            "Step 5: 空洞放射に適用 / Apply to cavity radiation",
            font_size=22, color=BLUE,
        )
        step5_label.next_to(result_box, DOWN, buff=0.4, aligned_edge=LEFT)

        # 代入する2つの関係式
        sub_u = MathTex(
            r"U = uV",
            r"\quad \Rightarrow \quad",
            r"\left(\frac{\partial U}{\partial V}\right)_T",
            r"= u",
            font_size=36,
        )
        sub_u[0].set_color(RED)
        sub_u[3].set_color(RED)

        sub_p = MathTex(
            r"P = \frac{u}{3}",
            r"\quad \Rightarrow \quad",
            r"\left(\frac{\partial P}{\partial T}\right)_V",
            r"= \frac{1}{3}\frac{du}{dT}",
            font_size=36,
        )
        sub_p[0].set_color(GREEN)
        sub_p[3].set_color(GREEN)

        subs = VGroup(sub_u, sub_p).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        subs.next_to(step5_label, DOWN, buff=0.5)

        self.play(Write(step5_label), run_time=0.8)
        self.play(Write(sub_u), run_time=1.5)
        self.play(Write(sub_p), run_time=1.5)
        self.wait(1.5)

        # =============================================
        # Step 6: 代入した結果
        # =============================================
        step6_label = Text(
            "Step 6: 代入 / Substitute",
            font_size=22, color=BLUE,
        )
        step6_label.move_to(step5_label.get_center())

        # 代入結果
        eq_sub = MathTex(
            r"u",
            r"=",
            r"\frac{T}{3}",
            r"\frac{du}{dT}",
            r"-",
            r"\frac{u}{3}",
            font_size=48,
        )
        eq_sub[0].set_color(RED)
        eq_sub[2].set_color(RED)
        eq_sub[3].set_color(GREEN)
        eq_sub[5].set_color(GREEN)
        eq_sub.move_to(DOWN * 0.5)

        note_sub = Text(
            "左辺: ∂U/∂V = u　右辺: P = u/3 を代入",
            font_size=16, color=WHITE,
        )
        note_sub.next_to(eq_sub, DOWN, buff=0.4)

        self.play(
            FadeOut(step5_label), FadeIn(step6_label),
            FadeOut(subs),
            run_time=0.6,
        )
        self.play(Write(eq_sub), run_time=1.5)
        self.play(FadeIn(note_sub))
        self.wait(2)

        # =============================================
        # Step 7: 整理して微分方程式 → 直接 du/u = 4dT/T
        # =============================================
        step7_label = Text(
            "Step 7: 整理 / Rearrange",
            font_size=22, color=BLUE,
        )
        step7_label.move_to(step6_label.get_center())

        self.play(
            FadeOut(step6_label), FadeIn(step7_label),
            FadeOut(note_sub),
            run_time=0.6,
        )

        eq_final = MathTex(
            r"\frac{du}{u}",
            r"=",
            r"4",
            r"\frac{dT}{T}",
            font_size=56,
        )
        eq_final[2].set_color(YELLOW)
        eq_final.move_to(DOWN * 0.5)

        note_final = Text(
            "変数分離して整理\nSeparate variables and simplify",
            font_size=16, color=WHITE,
        )
        note_final.next_to(eq_final, DOWN, buff=0.4)

        self.play(ReplacementTransform(eq_sub, eq_final), run_time=1.5)
        self.play(FadeIn(note_final))
        self.wait(2)

        # =============================================
        # Step 8: 積分して T^4 則
        # =============================================
        self.play(FadeOut(note_final))

        step8_label = Text(
            "Step 8: 積分 / Integrate",
            font_size=22, color=BLUE,
        )
        step8_label.move_to(step7_label.get_center())

        eq_integrate = MathTex(
            r"\ln u", r"=", r"4", r"\ln T", r"+ \text{const.}",
            font_size=48,
        )
        eq_integrate[2].set_color(YELLOW)
        eq_integrate.move_to(DOWN * 0.2)

        eq_t4 = MathTex(
            r"u", r"=", r"a", r"T", r"^4",
            font_size=60,
        )
        eq_t4[4].set_color(YELLOW)
        eq_t4.next_to(eq_integrate, DOWN, buff=0.6)

        t4_box = SurroundingRectangle(
            eq_t4, color=YELLOW, buff=0.25, stroke_width=3,
        )

        t4_note = Text(
            "4乗則の完成！ 4 = 3 (空間次元) + 1 (熱力学)\n"
            "The T⁴ law! 4 = 3 (spatial dim.) + 1 (thermodynamics)",
            font_size=18, color=YELLOW,
        )
        t4_note.next_to(t4_box, DOWN, buff=0.4)

        self.play(
            FadeOut(step7_label), FadeIn(step8_label),
            run_time=0.6,
        )
        # eq_final を上にずらす
        self.play(
            eq_final.animate.scale(0.65).next_to(result_box, DOWN, buff=0.3),
            run_time=0.8,
        )

        self.play(Write(eq_integrate), run_time=1.5)
        self.wait(1)
        self.play(Write(eq_t4), run_time=1.5)
        self.play(Create(t4_box))
        self.play(FadeIn(t4_note))
        self.wait(3)

        # フェードアウト
        self.play(FadeOut(VGroup(
            step8_label,
            result, result_box,
            eq_final,
            eq_integrate,
            eq_t4, t4_box,
            t4_note,
        )))
        self.wait(0.5)

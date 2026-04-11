"""
§3 プランクへの扉 — ステファン＝ボルツマン定数の正体

E = σT⁴ の σ が、プランク定数 h・光速 c・ボルツマン定数 k_B
という基本物理定数から構成されることを示すアニメーション。

使い方:
    manim -pql manim/stefan_boltzmann_constant.py StefanBoltzmannConstant
    manim -pqh manim/stefan_boltzmann_constant.py StefanBoltzmannConstant  # 高画質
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
    TransformMatchingTex,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    WHITE,
    YELLOW,
    RED,
    BLUE,
    GREEN,
    ORANGE,
    config,
)

config.background_color = "#1a1a2e"


class StefanBoltzmannConstant(Scene):
    def construct(self):
        # =============================================
        # Step 1: ステファン＝ボルツマンの法則を提示
        # =============================================
        sb_law = MathTex(
            r"E", r"=", r"\sigma", r"T^4",
            font_size=64,
        )
        sb_law[2].set_color(YELLOW)

        sb_note = Text(
            "ステファン＝ボルツマンの法則\nStefan–Boltzmann Law",
            font_size=22, color=WHITE,
        )
        sb_note.next_to(sb_law, DOWN, buff=0.6)

        self.play(Write(sb_law), run_time=1.5)
        self.play(FadeIn(sb_note))
        self.wait(1.5)

        # =============================================
        # Step 2: σ をハイライトして問いかけ
        # =============================================
        question = Text(
            "この σ の正体は？\nWhat is σ made of?",
            font_size=22, color=YELLOW,
        )
        question.next_to(sb_note, DOWN, buff=0.5)

        self.play(
            Indicate(sb_law[2], color=YELLOW, scale_factor=1.5),
            run_time=1.0,
        )
        self.play(FadeIn(question))
        self.wait(1.5)

        # =============================================
        # Step 3: σ の定義式を表示
        # =============================================
        self.play(FadeOut(question), FadeOut(sb_note))
        self.play(
            sb_law.animate.scale(0.7).to_edge(UP, buff=0.6),
            run_time=0.8,
        )
        sb_box = SurroundingRectangle(
            sb_law, color=WHITE, buff=0.15, stroke_width=1,
        )
        self.play(Create(sb_box), run_time=0.5)

        # σ の式を分子・分母のパーツごとに分割して
        # 各定数を確実にハイライトできるようにする
        sigma_eq = MathTex(
            r"\sigma",           # [0]
            r"=",                # [1]
            r"\frac{2\pi^5}{15}",  # [2]
            r"\cdot",            # [3]
            r"\frac{",           # [4]
            r"k_B",              # [5]  ← ボルツマン定数
            r"^{\,4}}{",         # [6]
            r"h",                # [7]  ← プランク定数
            r"^3",               # [8]
            r"\,",               # [9]
            r"c",                # [10] ← 光速
            r"^2}",              # [11]
            font_size=56,
        )
        sigma_eq[0].set_color(YELLOW)
        sigma_eq.move_to(DOWN * 0.3)

        self.play(Write(sigma_eq), run_time=2.5)
        self.wait(1.5)

        # =============================================
        # Step 4: 各定数をハイライトしながら説明
        # =============================================

        # --- k_B ---
        kb_label = Text(
            "ボルツマン定数 k_B\nBoltzmann constant",
            font_size=18, color=RED,
        )
        kb_value = MathTex(
            r"k_B = 1.381 \times 10^{-23} \; \text{J/K}",
            font_size=28, color=RED,
        )
        kb_group = VGroup(kb_label, kb_value).arrange(DOWN, buff=0.2)
        kb_group.next_to(sigma_eq, DOWN, buff=0.8)

        self.play(Indicate(sigma_eq[5], color=RED, scale_factor=1.3))
        self.play(FadeIn(kb_group))
        self.wait(1.5)
        self.play(FadeOut(kb_group))

        # --- h ---
        h_label = Text(
            "プランク定数 h\nPlanck constant",
            font_size=18, color=BLUE,
        )
        h_value = MathTex(
            r"h = 6.626 \times 10^{-34} \; \text{J} \cdot \text{s}",
            font_size=28, color=BLUE,
        )
        h_group = VGroup(h_label, h_value).arrange(DOWN, buff=0.2)
        h_group.next_to(sigma_eq, DOWN, buff=0.8)

        self.play(Indicate(sigma_eq[7], color=BLUE, scale_factor=1.3))
        self.play(FadeIn(h_group))
        self.wait(1.5)
        self.play(FadeOut(h_group))

        # --- c ---
        c_label = Text(
            "光速 c\nSpeed of light",
            font_size=18, color=GREEN,
        )
        c_value = MathTex(
            r"c = 2.998 \times 10^{8} \; \text{m/s}",
            font_size=28, color=GREEN,
        )
        c_group = VGroup(c_label, c_value).arrange(DOWN, buff=0.2)
        c_group.next_to(sigma_eq, DOWN, buff=0.8)

        self.play(Indicate(sigma_eq[10], color=GREEN, scale_factor=1.3))
        self.play(FadeIn(c_group))
        self.wait(1.5)
        self.play(FadeOut(c_group))

        # =============================================
        # Step 5: σ の数値を表示
        # =============================================
        sigma_value = MathTex(
            r"\sigma = 5.670 \times 10^{-8}"
            r"\; \text{W} \, \text{m}^{-2} \, \text{K}^{-4}",
            font_size=36, color=YELLOW,
        )
        sigma_value.next_to(sigma_eq, DOWN, buff=0.8)

        self.play(Write(sigma_value), run_time=1.5)
        self.wait(1)

        # =============================================
        # Step 6: まとめのメッセージ
        # =============================================
        summary = Text(
            "実験で得られた比例定数 σ は\n"
            "基本物理定数から理論的に導ける\n"
            "The empirical constant σ is\n"
            "derived from fundamental constants",
            font_size=20, color=WHITE,
        )
        summary.next_to(sigma_value, DOWN, buff=0.6)

        sigma_eq_box = SurroundingRectangle(
            sigma_eq, color=YELLOW, buff=0.2, stroke_width=3,
        )

        self.play(Create(sigma_eq_box), FadeIn(summary), run_time=1.5)
        self.wait(3)

        # フェードアウト
        self.play(FadeOut(VGroup(
            sb_law, sb_box,
            sigma_eq, sigma_eq_box,
            sigma_value, summary,
        )))
        self.wait(0.5)

"""
§3 ステファン＝ボルツマンの法則 E = σT^4 の曲線アニメーション

T=0 から曲線が伸びていき、T⁴ の急激な増加を視覚的に示す。
T が2倍になると E が16倍になることをマーカーで強調。

使い方:
    manim -pql manim/stefan_boltzmann_curve.py StefanBoltzmannCurve
    manim -pqh manim/stefan_boltzmann_curve.py StefanBoltzmannCurve  # 高画質
"""

import numpy as np
from manim import (
    Scene,
    Axes,
    Dot,
    DashedLine,
    MathTex,
    Text,
    VGroup,
    FadeIn,
    FadeOut,
    Write,
    Create,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    WHITE,
    YELLOW,
    RED,
    BLUE,
    config,
    rate_functions,
)

config.background_color = "#1a1a2e"

# σ は表示用にスケーリング（実際の値ではなくグラフ映えする係数）
SIGMA_DISPLAY = 1.0
T_MAX = 3.0  # 横軸の最大値（正規化した温度）
E_MAX = 90.0  # 縦軸の最大値


def e_func(t):
    """E = σT^4（表示用スケール）"""
    return SIGMA_DISPLAY * t ** 4


class StefanBoltzmannCurve(Scene):
    def construct(self):
        # --- 軸 ---
        axes = Axes(
            x_range=[0, T_MAX, 0.5],
            y_range=[0, E_MAX, 20],
            x_length=9,
            y_length=5.5,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
                "include_ticks": True,
                "include_tip": True,
            },
            tips=True,
        )
        axes.shift(DOWN * 0.3)

        # 軸ラベル（日英併記）
        x_label = MathTex("T", font_size=36, color=WHITE)
        x_label.next_to(axes.x_axis, RIGHT, buff=0.2)
        x_label_sub = Text(
            "絶対温度 / Absolute temp.",
            font_size=16, color=WHITE,
        )
        x_label_sub.next_to(x_label, DOWN, buff=0.15)

        y_label = MathTex("E", font_size=36, color=WHITE)
        y_label.next_to(axes.y_axis, UP, buff=0.2)
        y_label_sub = Text(
            "放射エネルギー / Radiant energy",
            font_size=16, color=WHITE,
        )
        y_label_sub.next_to(y_label, RIGHT, buff=0.15)

        # 数式
        formula = MathTex(
            r"E = \sigma T^4",
            font_size=44,
            color=YELLOW,
        )
        formula.to_edge(UP, buff=0.3).to_edge(RIGHT, buff=1.6)

        self.play(Create(axes), run_time=1.0)
        self.play(
            FadeIn(x_label), FadeIn(x_label_sub),
            FadeIn(y_label), FadeIn(y_label_sub),
            Write(formula),
            run_time=1.0,
        )

        # --- T=0 から曲線が伸びるアニメーション ---
        full_curve = axes.plot(
            e_func,
            x_range=[0, T_MAX, 0.01],
            color=RED,
            stroke_width=3,
        )

        self.play(
            Create(full_curve, rate_func=rate_functions.ease_in_quad),
            run_time=4.0,
        )
        self.wait(0.5)

        # --- T=1 と T=2 で E が16倍になることを示す ---
        t1 = 1.5
        t2 = t1 * 2
        e1 = e_func(t1)
        e2 = e_func(t2)

        # T=1 のマーカー
        p1 = axes.coords_to_point(t1, e1)
        dot1 = Dot(p1, color=BLUE, radius=0.08)
        dash_v1 = DashedLine(
            axes.coords_to_point(t1, 0), p1,
            color=BLUE, stroke_width=1.5, dash_length=0.1,
        )
        dash_h1 = DashedLine(
            axes.coords_to_point(0, e1), p1,
            color=BLUE, stroke_width=1.5, dash_length=0.1,
        )
        label_t1 = MathTex(f"T", font_size=28, color=BLUE)
        label_t1.next_to(axes.coords_to_point(t1, 0), DOWN, buff=0.25)
        label_e1 = MathTex(r"E", font_size=28, color=BLUE)
        label_e1.next_to(axes.coords_to_point(0, e1), LEFT, buff=0.25)

        # T=2 のマーカー
        p2 = axes.coords_to_point(t2, e2)
        dot2 = Dot(p2, color=YELLOW, radius=0.08)
        dash_v2 = DashedLine(
            axes.coords_to_point(t2, 0), p2,
            color=YELLOW, stroke_width=1.5, dash_length=0.1,
        )
        dash_h2 = DashedLine(
            axes.coords_to_point(0, e2), p2,
            color=YELLOW, stroke_width=1.5, dash_length=0.1,
        )
        label_t2 = MathTex(r"2T", font_size=28, color=YELLOW)
        label_t2.next_to(axes.coords_to_point(t2, 0), DOWN, buff=0.25)
        label_e2 = MathTex(r"16E", font_size=28, color=YELLOW)
        label_e2.next_to(axes.coords_to_point(0, e2), LEFT, buff=0.25)

        # T のマーカーを表示
        self.play(
            Create(dash_v1), Create(dash_h1), FadeIn(dot1),
            FadeIn(label_t1), FadeIn(label_e1),
            run_time=1.0,
        )
        self.wait(0.5)

        # 2T のマーカーを表示
        self.play(
            Create(dash_v2), Create(dash_h2), FadeIn(dot2),
            FadeIn(label_t2), FadeIn(label_e2),
            run_time=1.0,
        )

        # 「×16」の強調テキスト
        times_16 = Text(
            "温度 ×2 → エネルギー ×16\nTemp. ×2 → Energy ×16",
            font_size=24,
            color=YELLOW,
        )
        times_16.next_to(formula, DOWN, buff=0.4)
        self.play(Write(times_16), run_time=1.0)
        self.wait(3)

        # フェードアウト
        all_objects = VGroup(
            axes, x_label, x_label_sub, y_label, y_label_sub,
            formula, full_curve,
            dot1, dash_v1, dash_h1, label_t1, label_e1,
            dot2, dash_v2, dash_h2, label_t2, label_e2,
            times_16,
        )
        self.play(FadeOut(all_objects))
        self.wait(0.5)

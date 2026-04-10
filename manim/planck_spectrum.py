"""
§3 プランクの放射則 — 温度によるスペクトル変化

3000K から 4000K まで 10K ずつ温度を上げながら、
黒体放射スペクトルが連続的に変化する様子をアニメーションで示す。

使い方:
    manim -pql manim/planck_spectrum.py PlanckSpectrum
    manim -pqh manim/planck_spectrum.py PlanckSpectrum  # 高画質
"""

import numpy as np
from manim import (
    Scene,
    Axes,
    Rectangle,
    Text,
    MathTex,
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
    config,
    interpolate_color,
    RED,
    ORANGE,
)

config.background_color = "#1a1a2e"

# 物理定数
H = 6.626e-34
C = 3.0e8
K_B = 1.381e-23


def planck(lam_um, T):
    """プランクの放射則 B(λ, T)。λ はμm。"""
    lam = lam_um * 1e-6
    if lam <= 0 or T <= 0:
        return 0.0
    exponent = H * C / (lam * K_B * T)
    if exponent > 500:
        return 0.0
    return (2 * H * C**2 / lam**5) / (np.exp(exponent) - 1)


# Y軸スケーリング: 4000Kのピーク値を基準
PEAK_4000 = planck(2898.0 / 4000, 4000)
Y_SCALE = 1.0 / PEAK_4000 if PEAK_4000 > 0 else 1.0

# 軸の範囲
LAM_MIN = 0.1
LAM_MAX = 5.0
Y_MAX = 1.2  # 4000Kピーク = 1.0 に対して少し余裕

# 温度範囲
T_START = 3000
T_END = 4000
T_STEP = 10


class PlanckSpectrum(Scene):
    def construct(self):
        # --- 軸 ---
        axes = Axes(
            x_range=[0, LAM_MAX, 1.0],
            y_range=[0, Y_MAX, 0.2],
            x_length=9,
            y_length=5.0,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
                "include_ticks": True,
                "include_tip": True,
            },
            tips=True,
        )
        axes.shift(DOWN * 0.3)

        x_label = MathTex(
            r"\lambda", r"\;(\mu\text{m})", font_size=30, color=WHITE,
        )
        x_label.next_to(axes.x_axis, RIGHT, buff=0.2)

        y_label = Text(
            "放射輝度\nSpectral\nradiance",
            font_size=14, color=WHITE,
        )
        y_label.next_to(axes.y_axis, UP, buff=0.2).shift(LEFT * 0.3)

        formula = MathTex(
            r"B(\lambda, T) = \frac{2hc^2}{\lambda^5}"
            r"\frac{1}{e^{hc/\lambda k_B T} - 1}",
            font_size=28, color=YELLOW,
        )
        formula.to_edge(UP, buff=0.3).to_edge(RIGHT, buff=0.5)

        self.play(Create(axes), run_time=1.0)
        self.play(
            FadeIn(x_label), FadeIn(y_label),
            Write(formula),
            run_time=1.0,
        )
        self.wait(0.5)

        # --- 可視光帯域 ---
        vis_left = axes.c2p(0.38, 0)[0]
        vis_right = axes.c2p(0.75, 0)[0]
        vis_bottom = axes.c2p(0, 0)[1]
        vis_top = axes.c2p(0, Y_MAX)[1]

        vis_rect = Rectangle(
            width=vis_right - vis_left,
            height=vis_top - vis_bottom,
            fill_color=YELLOW, fill_opacity=0.08, stroke_width=0,
        )
        vis_rect.move_to(np.array([
            (vis_left + vis_right) / 2,
            (vis_bottom + vis_top) / 2,
            0,
        ]))
        vis_label = Text("可視光 / Visible", font_size=14, color=YELLOW)
        vis_label.move_to(np.array([
            (vis_left + vis_right) / 2, vis_top - 0.3, 0,
        ]))

        self.play(FadeIn(vis_rect), FadeIn(vis_label), run_time=0.5)

        # --- 温度ラベル（数式の下に配置） ---
        temp_text = Text(
            f"T = {T_START} K", font_size=28, color=RED,
        )
        temp_text.next_to(formula, DOWN, buff=0.4)
        self.play(FadeIn(temp_text))

        # --- 初期曲線 (3000K) ---
        def make_curve(T, color):
            def f(lam):
                val = planck(lam, T) * Y_SCALE
                return min(val, Y_MAX * 0.98)
            return axes.plot(
                f, x_range=[LAM_MIN, LAM_MAX, 0.01],
                color=color, stroke_width=2.5,
            )

        current_curve = make_curve(T_START, RED)
        self.play(Create(current_curve), run_time=1.5)
        self.wait(0.5)

        # --- 3000K → 4000K を 10K ずつアニメーション ---
        for T in range(T_START + T_STEP, T_END + T_STEP, T_STEP):
            frac = (T - T_START) / (T_END - T_START)
            color = interpolate_color(RED, ORANGE, frac)

            new_curve = make_curve(T, color)

            # 温度ラベル更新（数式の下に表示）
            new_temp = Text(f"T = {T} K", font_size=28, color=color)
            new_temp.next_to(formula, DOWN, buff=0.4)

            # 前の曲線を薄く残す（100Kごと）
            if (T - T_START) % 100 == 0 and T != T_END:
                ghost = current_curve.copy()
                ghost.set_stroke(opacity=0.2)
                self.add(ghost)

            self.remove(current_curve)
            self.add(new_curve)
            # 温度ラベルを同時に表示（remove→add で同一フレーム内更新）
            self.remove(temp_text)
            self.add(new_temp)
            current_curve = new_curve
            temp_text = new_temp
            self.wait(1 / 15, frozen_frame=False)

        self.wait(1)

        # --- 3000K の曲線を参考に重ねて表示 ---
        ref_curve = make_curve(T_START, RED)
        ref_curve.set_stroke(opacity=0.5)
        ref_label = Text("3000 K", font_size=18, color=RED)
        lam_peak_3000 = 2898.0 / T_START
        peak_val_3000 = planck(lam_peak_3000, T_START) * Y_SCALE
        ref_label.move_to(axes.c2p(lam_peak_3000 + 0.5, peak_val_3000 + 0.05))

        final_label = Text("4000 K", font_size=18, color=ORANGE)
        lam_peak_4000 = 2898.0 / T_END
        peak_val_4000 = planck(lam_peak_4000, T_END) * Y_SCALE
        final_label.move_to(axes.c2p(lam_peak_4000 + 0.4, peak_val_4000 + 0.05))

        self.play(
            FadeIn(ref_curve), FadeIn(ref_label), FadeIn(final_label),
            run_time=0.8,
        )
        self.wait(1)

        # --- テロップ ---
        sb_note = Text(
            "曲線の下の面積 = σT⁴（全放射エネルギー）\n"
            "Area under curve = σT⁴ (total radiant energy)",
            font_size=18, color=YELLOW,
        )
        sb_note.to_edge(DOWN, buff=0.4)

        wien_note = Text(
            "ピーク波長 λ_max ∝ 1/T（ウィーンの変位則）\n"
            "Peak wavelength λ_max ∝ 1/T (Wien's displacement law)",
            font_size=16, color=WHITE,
        )
        wien_note.next_to(sb_note, UP, buff=0.3)

        self.play(
            FadeOut(temp_text),
            FadeIn(wien_note), FadeIn(sb_note),
            run_time=0.8,
        )
        self.wait(3)

        # フェードアウト
        all_objects = VGroup(
            axes, x_label, y_label, formula,
            vis_rect, vis_label,
            current_curve, ref_curve,
            ref_label, final_label,
            sb_note, wien_note,
        )
        # ghostも消す
        self.play(FadeOut(all_objects), *[
            FadeOut(m) for m in self.mobjects if m not in all_objects
        ])
        self.wait(0.5)

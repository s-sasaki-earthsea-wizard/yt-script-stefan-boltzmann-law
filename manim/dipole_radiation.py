"""
§2 振動する電気双極子からの電磁波放射

原子核(+)と電子雲(-)が熱振動でずれ、振動双極子が形成され、
そこから電磁波が放射される様子をアニメーションにする。

使い方:
    manim -pql manim/dipole_radiation.py DipoleRadiation
    manim -pqh manim/dipole_radiation.py DipoleRadiation  # 高画質
"""

import numpy as np
from manim import (
    Scene,
    Dot,
    Circle,
    Arrow,
    DoubleArrow,
    Line,
    Text,
    MathTex,
    VGroup,
    FadeIn,
    FadeOut,
    Write,
    Create,
    ParametricFunction,
    UP,
    DOWN,
    LEFT,
    RIGHT,
    WHITE,
    BLUE,
    RED,
    YELLOW,
    ORANGE,
    config,
)

config.background_color = "#1a1a2e"

# 原子の位置
ATOM_CENTER = np.array([-3.5, 0.0, 0.0])
NUCLEUS_RADIUS = 0.15
ELECTRON_RADIUS = 0.45

# 振動パラメータ
VIB_FREQ = 1.5  # Hz
VIB_AMP = 0.4   # 電子雲のずれ幅

# 波の放射パラメータ
WAVE_ORIGIN_X = -1.5
WAVE_END_X = 6.5
WAVE_Y = 0.0


class DipoleRadiation(Scene):
    def construct(self):
        # =============================================
        # Part 1: 静止した原子の構造
        # =============================================
        # 原子核 (+)
        nucleus = Dot(ATOM_CENTER, radius=NUCLEUS_RADIUS, color=RED)
        nucleus_label = MathTex("+", font_size=28, color=RED)
        nucleus_label.move_to(ATOM_CENTER)

        # 電子雲 (-)
        electron_cloud = Circle(
            radius=ELECTRON_RADIUS, color=BLUE,
            stroke_width=2, fill_opacity=0.15, fill_color=BLUE,
        )
        electron_cloud.move_to(ATOM_CENTER)
        electron_label = MathTex("-", font_size=24, color=BLUE)
        electron_label.next_to(electron_cloud, UP, buff=0.1)

        atom_group = VGroup(electron_cloud, nucleus, nucleus_label, electron_label)

        # 説明テキスト
        static_note = Text(
            "静止状態: +と−の重心が一致\nAt rest: centers of + and − coincide",
            font_size=18, color=WHITE,
        )
        static_note.next_to(atom_group, DOWN, buff=0.8)

        self.play(FadeIn(atom_group), run_time=1.0)
        self.play(FadeIn(static_note))
        self.wait(2)

        # =============================================
        # Part 2: 熱振動で電子雲がずれる → 双極子
        # =============================================
        self.play(FadeOut(static_note))

        vib_note = Text(
            "熱振動 → +と−がずれる → 電気双極子\n"
            "Thermal vibration → charge separation → electric dipole",
            font_size=18, color=YELLOW,
        )
        vib_note.next_to(atom_group, DOWN, buff=0.8)

        # 双極子矢印 (p)
        dipole_arrow = Arrow(
            ATOM_CENTER, ATOM_CENTER + RIGHT * 0.5,
            color=YELLOW, stroke_width=3, buff=0,
            max_tip_length_to_length_ratio=0.3,
        )
        dipole_label = MathTex(r"\vec{p}", font_size=28, color=YELLOW)
        dipole_label.next_to(dipole_arrow, UP, buff=0.15)

        self.play(FadeIn(vib_note))
        self.wait(1)

        # 放射される波の表示エリア
        wave_label = Text(
            "放射される電磁波\nEmitted EM wave",
            font_size=16, color=ORANGE,
        )
        wave_label.move_to(np.array([2.5, 1.8, 0.0]))

        # 放射の矢印
        emit_arrow = Arrow(
            ATOM_CENTER + RIGHT * 0.8, np.array([WAVE_ORIGIN_X, 0, 0]),
            color=ORANGE, stroke_width=2, buff=0.1,
            max_tip_length_to_length_ratio=0.15,
        )

        self.play(FadeIn(wave_label), Create(emit_arrow), run_time=0.8)

        # マクスウェルの説明
        maxwell_note = Text(
            "振動する電荷 → 電磁波を放射\n"
            "Oscillating charge → emits EM radiation",
            font_size=16, color=WHITE,
        )
        maxwell_note.to_edge(DOWN, buff=0.4)

        self.play(FadeIn(maxwell_note))

        # =============================================
        # Part 3: 振動アニメーション + 波の放射
        # =============================================

        # 波のMobject (位相アニメーション用)
        def make_wave(phase):
            wave = ParametricFunction(
                lambda t, ph=phase: np.array([
                    WAVE_ORIGIN_X + t * (WAVE_END_X - WAVE_ORIGIN_X),
                    WAVE_Y + 0.3 * np.sin(
                        2 * np.pi * t * (WAVE_END_X - WAVE_ORIGIN_X) / 1.0 + ph
                    ) * np.exp(-0.15 * t * (WAVE_END_X - WAVE_ORIGIN_X)),
                    0.0,
                ]),
                t_range=[0, 1, 0.005],
                color=ORANGE,
                stroke_width=2.5,
            )
            return wave

        current_wave = make_wave(0)
        self.add(current_wave)

        # 振動のupdater
        elapsed = {"t": 0.0}

        def electron_updater(mob, dt):
            elapsed["t"] += dt
            t = elapsed["t"]
            offset = VIB_AMP * np.sin(2 * np.pi * VIB_FREQ * t)
            mob.move_to(ATOM_CENTER + RIGHT * offset)

        def elabel_updater(mob, dt):
            mob.next_to(electron_cloud, UP, buff=0.1)

        def dipole_arrow_updater(mob, dt):
            t = elapsed["t"]
            offset = VIB_AMP * np.sin(2 * np.pi * VIB_FREQ * t)
            if abs(offset) > 0.05:
                start = ATOM_CENTER
                end = ATOM_CENTER + RIGHT * offset * 1.2
                mob.put_start_and_end_on(start, end)
                mob.set_opacity(1)
            else:
                mob.set_opacity(0.2)

        def dlabel_updater(mob, dt):
            mob.next_to(dipole_arrow, UP, buff=0.15)

        def wave_updater(mob, dt):
            new_wave = make_wave(-elapsed["t"] * 8)
            mob.become(new_wave)

        electron_cloud.add_updater(electron_updater)
        electron_label.add_updater(elabel_updater)
        dipole_arrow.add_updater(dipole_arrow_updater)
        dipole_label.add_updater(dlabel_updater)
        current_wave.add_updater(wave_updater)

        self.add(dipole_arrow, dipole_label)
        self.wait(8, frozen_frame=False)

        # updater停止
        electron_cloud.clear_updaters()
        electron_label.clear_updaters()
        dipole_arrow.clear_updaters()
        dipole_label.clear_updaters()
        current_wave.clear_updaters()

        self.wait(1)

        # フェードアウト
        self.play(FadeOut(VGroup(
            atom_group, dipole_arrow, dipole_label,
            current_wave, emit_arrow,
            wave_label, vib_note, maxwell_note,
        )))
        self.wait(0.5)

"""
§2 格子振動に伴う熱放射 — 温度と放射波長の関係

温度が高いほど短波長・高エネルギー、低いほど長波長・低エネルギーの
電磁波が放射される様子をアニメーションにする。

使い方:
    manim -pql manim/thermal_radiation.py ThermalRadiation
    manim -pqh manim/thermal_radiation.py ThermalRadiation  # 高画質
"""

import numpy as np
from manim import (
    Scene,
    Dot,
    Line,
    Text,
    VGroup,
    FadeIn,
    FadeOut,
    Create,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    WHITE,
    BLUE,
    RED,
    YELLOW,
    ORANGE,
    ParametricFunction,
    Arrow,
    Rectangle,
    config,
)

config.background_color = "#1a1a2e"

# 格子パラメータ（左側の小さな格子）
ROWS = 3
COLS = 3
SPACING = 0.6
ATOM_RADIUS = 0.08

# 温度フェーズ: (ラベル, 振動振幅, 波の波長, 波の振幅, 持続時間, 原子色, 波色)
TEMP_PHASES = [
    ("T = 1000 K　短波長 / Short λ", 0.15, 0.4, 0.35, 5.0, RED, "#ff4444"),
    ("T = 600 K", 0.10, 0.7, 0.25, 5.0, ORANGE, ORANGE),
    ("T = 300 K　長波長 / Long λ", 0.05, 1.2, 0.15, 5.0, "#66bbff", "#66bbff"),
]

WAVE_X_START = 0.5
WAVE_X_END = 6.5
WAVE_Y_CENTER = 0.0


class ThermalRadiation(Scene):
    def construct(self):
        # --- 左側：格子 ---
        lattice_center_x = -4.5
        lattice_center_y = 0.0
        offset_x = lattice_center_x - (COLS - 1) * SPACING / 2
        offset_y = lattice_center_y - (ROWS - 1) * SPACING / 2

        equilibrium = {}
        for r in range(ROWS):
            for c in range(COLS):
                equilibrium[(r, c)] = np.array([
                    offset_x + c * SPACING,
                    offset_y + r * SPACING,
                    0.0,
                ])

        rng = np.random.default_rng(42)
        phases = {
            (r, c): rng.uniform(0, 2 * np.pi, size=2)
            for r in range(ROWS) for c in range(COLS)
        }
        freqs = {
            (r, c): rng.uniform(1.5, 3.0, size=2)
            for r in range(ROWS) for c in range(COLS)
        }

        atoms = {}
        for r in range(ROWS):
            for c in range(COLS):
                dot = Dot(
                    point=equilibrium[(r, c)],
                    radius=ATOM_RADIUS,
                    color=RED,
                )
                atoms[(r, c)] = dot

        bonds = []
        bond_pairs = []
        for r in range(ROWS):
            for c in range(COLS):
                if c + 1 < COLS:
                    line = Line(
                        equilibrium[(r, c)],
                        equilibrium[(r, c + 1)],
                        stroke_width=1.5, color=WHITE, stroke_opacity=0.4,
                    )
                    bonds.append(line)
                    bond_pairs.append(((r, c), (r, c + 1)))
                if r + 1 < ROWS:
                    line = Line(
                        equilibrium[(r, c)],
                        equilibrium[(r + 1, c)],
                        stroke_width=1.5, color=WHITE, stroke_opacity=0.4,
                    )
                    bonds.append(line)
                    bond_pairs.append(((r, c), (r + 1, c)))

        lattice_group = VGroup(*bonds, *atoms.values())

        # --- 中央：放射の矢印 ---
        arrow = Arrow(
            start=np.array([-3.2, 0, 0]),
            end=np.array([-1.0, 0, 0]),
            color=WHITE,
            stroke_width=2,
            buff=0,
        )
        arrow_label = Text(
            "熱放射 / Thermal radiation",
            font_size=18,
            color=WHITE,
        )
        arrow_label.next_to(arrow, UP, buff=0.2)

        # --- 温度ラベル（下部） ---
        temp_label = Text(
            TEMP_PHASES[0][0], font_size=28, color=TEMP_PHASES[0][5]
        )
        temp_label.to_edge(DOWN, buff=0.5)

        # --- 波長ラベル（右上） ---
        wave_info = Text("λ", font_size=24, color=WHITE)
        wave_info.move_to(np.array([3.5, 2.5, 0]))

        # 初期表示
        self.play(FadeIn(lattice_group), FadeIn(arrow), FadeIn(arrow_label))
        self.play(FadeIn(temp_label))

        def get_displaced_pos(key, amplitude, t):
            eq = equilibrium[key]
            ph = phases[key]
            fr = freqs[key]
            dx = amplitude * np.sin(2 * np.pi * fr[0] * t + ph[0])
            dy = amplitude * np.sin(2 * np.pi * fr[1] * t + ph[1])
            return eq + np.array([dx, dy, 0.0])

        def make_wave(wavelength, wave_amp, wave_color, phase_offset=0.0):
            """正弦波を生成（放射された電磁波を表現）"""
            wave = ParametricFunction(
                lambda t, wl=wavelength, wa=wave_amp, po=phase_offset: np.array([
                    WAVE_X_START + t * (WAVE_X_END - WAVE_X_START),
                    WAVE_Y_CENTER + wa * np.sin(
                        2 * np.pi * t * (WAVE_X_END - WAVE_X_START) / wl + po
                    ),
                    0.0,
                ]),
                t_range=[0, 1, 0.005],
                color=wave_color,
                stroke_width=3,
            )
            return wave

        # --- 各温度フェーズ ---
        current_wave = None

        for i, (label_text, vib_amp, wavelength, wave_amp, duration,
                atom_color, wave_color) in enumerate(TEMP_PHASES):

            # 温度ラベル更新
            new_label = Text(label_text, font_size=28, color=atom_color)
            new_label.to_edge(DOWN, buff=0.5)

            # 波を生成
            new_wave = make_wave(wavelength, wave_amp, wave_color)

            if current_wave is None:
                self.play(
                    FadeOut(temp_label), FadeIn(new_label),
                    Create(new_wave),
                    run_time=0.8,
                )
            else:
                self.play(
                    FadeOut(temp_label), FadeIn(new_label),
                    FadeOut(current_wave), FadeIn(new_wave),
                    run_time=0.8,
                )
            temp_label = new_label
            current_wave = new_wave

            # 格子振動 + 波の位相アニメーション
            elapsed = {"t": 0.0}

            def make_atom_updater(key, amp):
                def updater(mob, dt):
                    elapsed["t"] += dt / len(atoms)
                    pos = get_displaced_pos(key, amp, elapsed["t"])
                    mob.move_to(pos)
                return updater

            def make_bond_updater(pair, amp):
                def updater(mob, dt):
                    p1 = get_displaced_pos(pair[0], amp, elapsed["t"])
                    p2 = get_displaced_pos(pair[1], amp, elapsed["t"])
                    mob.put_start_and_end_on(p1, p2)
                return updater

            def make_wave_updater(wl, wa, wc):
                def updater(mob, dt):
                    new = make_wave(wl, wa, wc, phase_offset=-elapsed["t"] * 6)
                    mob.become(new)
                return updater

            for key, dot in atoms.items():
                dot.add_updater(make_atom_updater(key, vib_amp))
                dot.set_color(atom_color)
            for bond, pair in zip(bonds, bond_pairs):
                bond.add_updater(make_bond_updater(pair, vib_amp))
            current_wave.add_updater(make_wave_updater(wavelength, wave_amp, wave_color))

            self.wait(duration)

            for dot in atoms.values():
                dot.clear_updaters()
            for bond in bonds:
                bond.clear_updaters()
            current_wave.clear_updaters()

            elapsed["t"] = 0.0

        self.wait(1)
        self.play(FadeOut(
            VGroup(lattice_group, arrow, arrow_label, temp_label, current_wave)
        ))
        self.wait(0.5)

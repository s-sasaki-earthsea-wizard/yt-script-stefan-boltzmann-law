"""
§2 フォノンの格子振動が温度低下とともに減衰していくアニメーション

使い方:
    manim -pql manim/phonon_lattice.py PhononLatticeVibration
    manim -pqh manim/phonon_lattice.py PhononLatticeVibration  # 高画質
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
    DOWN,
    WHITE,
    BLUE,
    RED,
    YELLOW,
    config,
)

config.background_color = "#1a1a2e"

# 格子パラメータ
ROWS = 5
COLS = 7
SPACING = 1.0
ATOM_RADIUS = 0.12

# 温度フェーズ: (日本語ラベル, 英語ラベル, 振幅, 持続時間, 色)
TEMP_PHASES = [
    ("T = 1000 K　高温 / High temp.", 0.25, 4.0, RED),
    ("T = 600 K", 0.15, 4.0, YELLOW),
    ("T = 300 K　室温 / Room temp.", 0.08, 4.0, "#66bbff"),
    ("T → 0 K", 0.02, 4.0, BLUE),
]


class PhononLatticeVibration(Scene):
    def construct(self):
        # 格子の平衡位置を計算（中央寄せ）
        offset_x = -(COLS - 1) * SPACING / 2
        offset_y = -(ROWS - 1) * SPACING / 2
        equilibrium = {}
        for r in range(ROWS):
            for c in range(COLS):
                equilibrium[(r, c)] = np.array([
                    offset_x + c * SPACING,
                    offset_y + r * SPACING,
                    0.0,
                ])

        # 各原子にランダムな位相を割り当て（自然な振動のため）
        rng = np.random.default_rng(42)
        phases = {
            (r, c): rng.uniform(0, 2 * np.pi, size=2)
            for r in range(ROWS)
            for c in range(COLS)
        }
        # 各原子の振動周波数にばらつきを持たせる
        freqs = {
            (r, c): rng.uniform(1.5, 3.0, size=2)
            for r in range(ROWS)
            for c in range(COLS)
        }

        # 原子（Dot）を生成
        atoms = {}
        for r in range(ROWS):
            for c in range(COLS):
                dot = Dot(
                    point=equilibrium[(r, c)],
                    radius=ATOM_RADIUS,
                    color=RED,
                )
                atoms[(r, c)] = dot

        # ボンド（結合線）を生成 — 水平・垂直の最近接
        bonds = []
        bond_pairs = []
        for r in range(ROWS):
            for c in range(COLS):
                if c + 1 < COLS:
                    line = Line(
                        equilibrium[(r, c)],
                        equilibrium[(r, c + 1)],
                        stroke_width=1.5,
                        color=WHITE,
                        stroke_opacity=0.4,
                    )
                    bonds.append(line)
                    bond_pairs.append(((r, c), (r, c + 1)))
                if r + 1 < ROWS:
                    line = Line(
                        equilibrium[(r, c)],
                        equilibrium[(r + 1, c)],
                        stroke_width=1.5,
                        color=WHITE,
                        stroke_opacity=0.4,
                    )
                    bonds.append(line)
                    bond_pairs.append(((r, c), (r + 1, c)))

        lattice_group = VGroup(*bonds, *atoms.values())
        self.play(FadeIn(lattice_group))

        # 温度ラベル
        temp_label = Text(
            TEMP_PHASES[0][0], font_size=32, color=TEMP_PHASES[0][3]
        )
        temp_label.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(temp_label))

        def get_displaced_pos(key, amplitude, t):
            """平衡位置からの変位を計算"""
            eq = equilibrium[key]
            ph = phases[key]
            fr = freqs[key]
            dx = amplitude * np.sin(2 * np.pi * fr[0] * t + ph[0])
            dy = amplitude * np.sin(2 * np.pi * fr[1] * t + ph[1])
            return eq + np.array([dx, dy, 0.0])

        # 各温度フェーズのアニメーション
        for i, (label_text, amplitude, duration, color) in enumerate(TEMP_PHASES):
            # 温度ラベルを更新
            new_label = Text(label_text, font_size=32, color=color)
            new_label.to_edge(DOWN, buff=0.5)
            self.play(
                FadeOut(temp_label),
                FadeIn(new_label),
                run_time=0.5,
            )
            temp_label = new_label

            # updaterで振動をアニメーション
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

            # updaterを付与
            for key, dot in atoms.items():
                dot.add_updater(make_atom_updater(key, amplitude))
                dot.set_color(color)
            for bond, pair in zip(bonds, bond_pairs):
                bond.add_updater(make_bond_updater(pair, amplitude))

            self.wait(duration)

            # updaterを除去
            for dot in atoms.values():
                dot.clear_updaters()
            for bond in bonds:
                bond.clear_updaters()

            elapsed["t"] = 0.0

        self.wait(1)
        self.play(FadeOut(VGroup(lattice_group, temp_label)))
        self.wait(0.5)

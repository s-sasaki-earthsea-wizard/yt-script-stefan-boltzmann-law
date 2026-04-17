"""
§3 黒体の光吸収と熱放射

黒体が受けた光をすべて吸収し、そのエネルギーが原子の振動に変わり、
純粋に熱放射だけを放出する過程を示すアニメーション。

L65-67:
  黒体というのは真っ黒で光のエネルギーをすべて吸収する物体のことです。
  光のエネルギーをすべて吸収するので、そのエネルギーはすべて原子の振動に変わります。
  つまり黒体から出る光は、純粋に熱放射だけなんです。

使い方:
    manim -pql manim/blackbody_absorption.py BlackbodyAbsorption
    manim -pqh manim/blackbody_absorption.py BlackbodyAbsorption
"""

import numpy as np
from manim import (
    Scene,
    Rectangle,
    RoundedRectangle,
    Circle,
    Arrow,
    Line,
    Dot,
    Text,
    VGroup,
    FadeIn,
    FadeOut,
    Create,
    GrowFromCenter,
    ShrinkToCenter,
    DOWN,
    UP,
    LEFT,
    RIGHT,
    WHITE,
    YELLOW,
    RED,
    config,
    rate_functions,
)

config.background_color = "#1a1a2e"

# 色
VISIBLE_COLOR = "#ffee88"
GLOW_COLOR = "#ff7744"
THERMAL_COLOR = "#ff5533"
BB_FILL = "#0a0a0a"
ATOM_COLOR = "#aaaacc"

# 格子パラメータ
LATTICE_ROWS = 3
LATTICE_COLS = 4
LATTICE_SPACING = 0.45
ATOM_RADIUS = 0.07


def _make_incoming_arrow(start, end, color=VISIBLE_COLOR):
    """入射光の矢印を生成する。"""
    return Arrow(
        start=np.array(start),
        end=np.array(end),
        color=color,
        stroke_width=5,
        buff=0.0,
        max_tip_length_to_length_ratio=0.12,
    )


def _make_lattice(center_x, center_y):
    """原子格子 (ドットとバネ) を生成する。"""
    ox = center_x - (LATTICE_COLS - 1) * LATTICE_SPACING / 2
    oy = center_y - (LATTICE_ROWS - 1) * LATTICE_SPACING / 2

    atoms = {}
    dots = VGroup()
    bonds = VGroup()

    for r in range(LATTICE_ROWS):
        for c in range(LATTICE_COLS):
            pos = np.array([ox + c * LATTICE_SPACING,
                            oy + r * LATTICE_SPACING, 0.0])
            atoms[(r, c)] = pos
            dot = Dot(pos, radius=ATOM_RADIUS, color=ATOM_COLOR)
            dots.add(dot)

    for r in range(LATTICE_ROWS):
        for c in range(LATTICE_COLS):
            if c < LATTICE_COLS - 1:
                bond = Line(atoms[(r, c)], atoms[(r, c + 1)],
                            stroke_width=1.5, color=ATOM_COLOR)
                bond.set_opacity(0.5)
                bonds.add(bond)
            if r < LATTICE_ROWS - 1:
                bond = Line(atoms[(r, c)], atoms[(r + 1, c)],
                            stroke_width=1.5, color=ATOM_COLOR)
                bond.set_opacity(0.5)
                bonds.add(bond)

    return atoms, dots, bonds


class BlackbodyAbsorption(Scene):
    def construct(self):
        # ==========================================================
        # Phase 1: 黒体を表示
        # ==========================================================
        body = RoundedRectangle(
            height=2.8, width=2.8,
            corner_radius=0.15,
            fill_color=BB_FILL, fill_opacity=0.95,
            stroke_color=WHITE, stroke_width=1.5,
        )

        title = Text(
            "黒体 / Blackbody", font_size=24, color=WHITE,
        ).next_to(body, DOWN, buff=0.4)

        self.play(FadeIn(body), FadeIn(title), run_time=1.0)
        self.wait(0.5)

        # ==========================================================
        # Phase 2: 光が入射 → すべて吸収
        # ==========================================================
        caption_absorb = Text(
            "光をすべて吸収 / Absorbs all light",
            font_size=22, color=GLOW_COLOR,
        ).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(caption_absorb), run_time=0.5)

        edge = 1.4  # 黒体表面 (矢印の到達点)
        far = 3.8   # 矢印の起点

        incoming_specs = [
            # (start, end)
            ([-far, 0.5, 0], [-edge, 0.2, 0]),
            ([-far, -0.4, 0], [-edge, -0.15, 0]),
            ([far, 0.3, 0], [edge, 0.1, 0]),
            ([far, -0.6, 0], [edge, -0.25, 0]),
            ([0.4, far, 0], [0.15, edge, 0]),
            ([-0.3, far, 0], [-0.1, edge, 0]),
            ([0.5, -far, 0], [0.2, -edge, 0]),
            ([-0.5, -far, 0], [-0.2, -edge, 0]),
        ]

        arrows = [_make_incoming_arrow(s, e) for s, e in incoming_specs]
        self.play(*[Create(a) for a in arrows], run_time=1.0)
        self.wait(0.3)

        # 吸収: 矢印が消え、黒体がほんのり発熱色に
        self.play(
            *[FadeOut(a) for a in arrows],
            body.animate.set_fill(GLOW_COLOR, 0.6),
            run_time=1.2,
        )
        self.wait(1.0)

        # ==========================================================
        # Phase 3: エネルギー → 原子の振動
        # ==========================================================
        caption_vibration = Text(
            "エネルギーが原子の振動に変わる\nEnergy converts to atomic vibrations",
            font_size=20, color=WHITE,
        ).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(caption_absorb), FadeIn(caption_vibration), run_time=0.6)

        # 黒体内部に格子を表示
        atoms_eq, dots, bonds = _make_lattice(0, 0)
        lattice = VGroup(bonds, dots)
        self.play(FadeIn(lattice), run_time=0.8)
        self.wait(0.3)

        # 振動アニメーション
        np_rng = np.random.default_rng(42)

        for cycle in range(6):
            amp = 0.12 if cycle < 4 else 0.08
            displacements = {}
            for key in atoms_eq:
                displacements[key] = np_rng.uniform(-amp, amp, size=2)

            new_dots = VGroup()
            new_bonds = VGroup()
            new_pos = {}

            for idx, (r, c) in enumerate(sorted(atoms_eq.keys())):
                eq = atoms_eq[(r, c)]
                dx, dy = displacements[(r, c)]
                p = eq + np.array([dx, dy, 0.0])
                new_pos[(r, c)] = p
                new_dot = Dot(p, radius=ATOM_RADIUS,
                              color=RED if cycle < 4 else ATOM_COLOR)
                new_dots.add(new_dot)

            for r in range(LATTICE_ROWS):
                for c in range(LATTICE_COLS):
                    if c < LATTICE_COLS - 1:
                        b = Line(new_pos[(r, c)], new_pos[(r, c + 1)],
                                 stroke_width=1.5,
                                 color=RED if cycle < 4 else ATOM_COLOR)
                        b.set_opacity(0.5)
                        new_bonds.add(b)
                    if r < LATTICE_ROWS - 1:
                        b = Line(new_pos[(r, c)], new_pos[(r + 1, c)],
                                 stroke_width=1.5,
                                 color=RED if cycle < 4 else ATOM_COLOR)
                        b.set_opacity(0.5)
                        new_bonds.add(b)

            new_lattice = VGroup(new_bonds, new_dots)
            self.play(
                lattice.animate.become(new_lattice),
                run_time=0.35,
                rate_func=rate_functions.smooth,
            )

        self.wait(0.5)

        # ==========================================================
        # Phase 4: 熱放射を放出
        # ==========================================================
        caption_thermal = Text(
            "出る光は純粋に熱放射だけ\nEmits only thermal radiation",
            font_size=20, color=THERMAL_COLOR,
        ).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(caption_vibration), FadeIn(caption_thermal), run_time=0.6)

        # 格子をフェードアウトし、黒体を発熱色のまま維持
        self.play(FadeOut(lattice), run_time=0.5)

        # 熱放射を波紋のように放出
        rings = []
        for i in range(4):
            ring = Circle(
                radius=0.3,
                stroke_color=THERMAL_COLOR,
                stroke_width=3,
                stroke_opacity=0.8,
                fill_opacity=0,
            )
            rings.append(ring)

        for wave in range(3):
            batch = rings[:3] if wave == 0 else [
                Circle(radius=0.3, stroke_color=THERMAL_COLOR,
                       stroke_width=3, stroke_opacity=0.8, fill_opacity=0)
                for _ in range(3)
            ]
            anims = []
            for i, ring in enumerate(batch):
                ring.move_to(body.get_center())
                self.add(ring)
                target_radius = 2.5 + i * 0.5
                anims.append(
                    ring.animate.scale(target_radius / 0.3).set_opacity(0)
                )
            self.play(*anims, run_time=1.5)
            for ring in batch:
                self.remove(ring)

        # 熱放射の矢印 (放射状)
        thermal_arrows = []
        for angle_deg in range(0, 360, 45):
            angle = np.radians(angle_deg)
            start = np.array([1.5 * np.cos(angle), 1.5 * np.sin(angle), 0])
            end = np.array([2.8 * np.cos(angle), 2.8 * np.sin(angle), 0])
            ta = Arrow(
                start=start, end=end,
                color=THERMAL_COLOR, stroke_width=4, buff=0.0,
                max_tip_length_to_length_ratio=0.15,
            )
            thermal_arrows.append(ta)

        thermal_label = Text(
            "熱放射 / Thermal radiation",
            font_size=18, color=THERMAL_COLOR,
        ).move_to([0, 2.2, 0])

        self.play(
            *[Create(a) for a in thermal_arrows],
            FadeIn(thermal_label),
            run_time=1.2,
        )
        self.wait(3.0)

        # ==========================================================
        # 全フェードアウト
        # ==========================================================
        all_objs = VGroup(
            body, title, caption_thermal, thermal_label,
            *thermal_arrows,
        )
        self.play(FadeOut(all_objs), run_time=1.0)
        self.wait(0.5)

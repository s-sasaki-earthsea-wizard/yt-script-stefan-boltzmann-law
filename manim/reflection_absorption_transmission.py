"""
§4 物体の光学的振る舞い — 黒体・金属・ガラス

入射光が物体に当たったときの振る舞いを、黒体（ε=1, 全吸収）・
金属（ε≈0, 全反射）・ガラス（吸収 + 反射 + 透過）の 3 パターンで
比較するアニメーション。さらに可視光と赤外線で挙動が変わる
ことを示す（普通のガラスは赤外線をほぼ透過しない）。

L136-142 のサーモグラフィーの弱点
  - ピカピカの金属は放射率が低く反射が支配する
  - 普通のガラスは赤外線を透過しないため向こう側が見えない
を補強する。

使い方:
    manim -pql manim/reflection_absorption_transmission.py ReflectionAbsorptionTransmission
    manim -pqh manim/reflection_absorption_transmission.py ReflectionAbsorptionTransmission
"""

import numpy as np
from manim import (
    Scene,
    Rectangle,
    Arrow,
    DashedLine,
    Text,
    VGroup,
    FadeIn,
    FadeOut,
    Create,
    DOWN,
    WHITE,
    YELLOW,
    RED,
    GREY,
    config,
)

config.background_color = "#1a1a2e"

# レイアウト定数
COLUMN_X = [-4.8, 0.0, 4.8]
PLATE_HEIGHT = 2.0
PLATE_WIDTH = 0.25
BEAM_OFFSET = 1.8
BEAM_DY = 1.0

# 色
VISIBLE_COLOR = "#ffee88"   # 可視光（黄白）
IR_COLOR = "#ff4455"        # 赤外線（赤）
GLOW_COLOR = "#ff7744"      # 吸収による発熱感

BB_FILL = "#0a0a0a"         # 黒体
METAL_FILL = "#d0d4d8"      # 金属
GLASS_FILL = "#9fd4ff"      # ガラス


def _incoming_arrow(x_c, color):
    return Arrow(
        start=np.array([x_c - BEAM_OFFSET, -BEAM_DY, 0.0]),
        end=np.array([x_c - PLATE_WIDTH / 2, 0.0, 0.0]),
        color=color, stroke_width=5, buff=0.0,
        max_tip_length_to_length_ratio=0.12,
    )


def _reflected_arrow(x_c, color, opacity=1.0):
    arrow = Arrow(
        start=np.array([x_c - PLATE_WIDTH / 2, 0.0, 0.0]),
        end=np.array([x_c - BEAM_OFFSET, BEAM_DY, 0.0]),
        color=color, stroke_width=5, buff=0.0,
        max_tip_length_to_length_ratio=0.12,
    )
    arrow.set_opacity(opacity)
    return arrow


def _transmitted_arrow(x_c, color, opacity=1.0):
    arrow = Arrow(
        start=np.array([x_c + PLATE_WIDTH / 2, 0.0, 0.0]),
        end=np.array([x_c + BEAM_OFFSET, BEAM_DY, 0.0]),
        color=color, stroke_width=5, buff=0.0,
        max_tip_length_to_length_ratio=0.12,
    )
    arrow.set_opacity(opacity)
    return arrow


class ReflectionAbsorptionTransmission(Scene):
    def construct(self):
        # =====================================================
        # セットアップ: 3 枚の板と材質ラベル
        # =====================================================
        materials = [
            ("黒体 / Blackbody", "ε = 1", BB_FILL),
            ("金属 / Metal", "ε ≈ 0", METAL_FILL),
            ("ガラス / Glass", "", GLASS_FILL),
        ]
        plates = []
        name_labels = []
        eps_labels = []
        for x, (name, eps, fill) in zip(COLUMN_X, materials):
            plate = Rectangle(
                height=PLATE_HEIGHT, width=PLATE_WIDTH,
                fill_color=fill, fill_opacity=0.9,
                stroke_color=WHITE, stroke_width=1.5,
            ).move_to([x, 0.0, 0.0])
            plates.append(plate)

            name_label = Text(name, font_size=20, color=WHITE)
            name_label.move_to([x, -1.55, 0.0])
            name_labels.append(name_label)

            if eps:
                eps_label = Text(eps, font_size=18, color=YELLOW)
                eps_label.move_to([x, -1.9, 0.0])
                eps_labels.append(eps_label)

        self.play(
            *[FadeIn(p) for p in plates],
            *[FadeIn(lbl) for lbl in name_labels],
            *[FadeIn(lbl) for lbl in eps_labels],
            run_time=1.0,
        )
        self.wait(0.5)

        # =====================================================
        # Scene A: 可視光を当てる
        # =====================================================
        scene_a_label = Text(
            "可視光を当てる / Shine visible light",
            font_size=24, color=VISIBLE_COLOR,
        )
        scene_a_label.to_edge(DOWN, buff=0.4)
        self.play(FadeIn(scene_a_label))

        incomings_a = [_incoming_arrow(x, VISIBLE_COLOR) for x in COLUMN_X]
        self.play(*[Create(a) for a in incomings_a], run_time=0.8)
        self.wait(0.3)

        # 応答: 黒体=吸収 / 金属=反射 / ガラス=3 分岐
        metal_refl_a = _reflected_arrow(COLUMN_X[1], VISIBLE_COLOR)
        glass_refl_a = _reflected_arrow(COLUMN_X[2], VISIBLE_COLOR, opacity=0.55)
        glass_trans_a = _transmitted_arrow(COLUMN_X[2], VISIBLE_COLOR, opacity=0.95)

        bb_behavior_a = Text(
            "吸収 / Absorb",
            font_size=18, color=GLOW_COLOR,
        ).move_to([COLUMN_X[0], 1.55, 0.0])
        metal_behavior_a = Text(
            "反射 / Reflect",
            font_size=18, color=VISIBLE_COLOR,
        ).move_to([COLUMN_X[1], 1.55, 0.0])
        glass_behavior_a = Text(
            "吸収 + 反射 + 透過\nAbsorb + Reflect + Transmit",
            font_size=15, color=WHITE,
        ).move_to([COLUMN_X[2], 1.65, 0.0])

        self.play(
            plates[0].animate.set_fill(GLOW_COLOR, 1.0),
            FadeIn(bb_behavior_a),
            Create(metal_refl_a),
            FadeIn(metal_behavior_a),
            Create(glass_refl_a),
            Create(glass_trans_a),
            plates[2].animate.set_fill(GLOW_COLOR, 0.5),
            FadeIn(glass_behavior_a),
            run_time=1.4,
        )
        self.wait(3.0)

        # リセット（板の色を元に戻し、光線・ラベルを消す）
        self.play(
            *[FadeOut(a) for a in incomings_a],
            FadeOut(metal_refl_a),
            FadeOut(glass_refl_a),
            FadeOut(glass_trans_a),
            FadeOut(bb_behavior_a),
            FadeOut(metal_behavior_a),
            FadeOut(glass_behavior_a),
            plates[0].animate.set_fill(BB_FILL, 0.9),
            plates[2].animate.set_fill(GLASS_FILL, 0.9),
            run_time=0.8,
        )

        # =====================================================
        # 遷移: 赤外線では？
        # =====================================================
        transition = Text(
            "では赤外線だと？ / What about infrared?",
            font_size=26, color=IR_COLOR,
        )
        transition.to_edge(DOWN, buff=0.4)
        self.play(FadeOut(scene_a_label), FadeIn(transition))
        self.wait(1.2)

        scene_b_label = Text(
            "赤外線を当てる / Shine infrared",
            font_size=24, color=IR_COLOR,
        )
        scene_b_label.to_edge(DOWN, buff=0.4)
        self.play(FadeOut(transition), FadeIn(scene_b_label))

        # =====================================================
        # Scene B: 赤外線を当てる
        # =====================================================
        incomings_b = [_incoming_arrow(x, IR_COLOR) for x in COLUMN_X]
        self.play(*[Create(a) for a in incomings_b], run_time=0.8)
        self.wait(0.3)

        metal_refl_b = _reflected_arrow(COLUMN_X[1], IR_COLOR)
        # ガラス: 透過なし！吸収 + 反射のみ
        glass_refl_b = _reflected_arrow(COLUMN_X[2], IR_COLOR, opacity=0.75)

        # 透過が「消えた」ことを明示するために破線の跡と × を置く
        ghost_trans = DashedLine(
            start=np.array([COLUMN_X[2] + PLATE_WIDTH / 2, 0.0, 0.0]),
            end=np.array([COLUMN_X[2] + BEAM_OFFSET, BEAM_DY, 0.0]),
            color=GREY, stroke_width=2,
            dash_length=0.12,
        )
        x_mark = Text("×", font_size=48, color=RED)
        x_mark.move_to(ghost_trans.get_center())

        bb_behavior_b = Text(
            "吸収 / Absorb",
            font_size=18, color=GLOW_COLOR,
        ).move_to([COLUMN_X[0], 1.55, 0.0])
        metal_behavior_b = Text(
            "反射 / Reflect",
            font_size=18, color=IR_COLOR,
        ).move_to([COLUMN_X[1], 1.55, 0.0])
        glass_behavior_b = Text(
            "吸収 + 反射 (透過なし)\nAbsorb + Reflect (No transmit)",
            font_size=15, color=WHITE,
        ).move_to([COLUMN_X[2], 1.65, 0.0])

        self.play(
            plates[0].animate.set_fill(GLOW_COLOR, 1.0),
            FadeIn(bb_behavior_b),
            Create(metal_refl_b),
            FadeIn(metal_behavior_b),
            Create(glass_refl_b),
            plates[2].animate.set_fill(GLOW_COLOR, 0.7),
            Create(ghost_trans),
            FadeIn(glass_behavior_b),
            run_time=1.4,
        )
        self.play(FadeIn(x_mark), run_time=0.4)
        self.wait(3.0)

        # =====================================================
        # まとめ
        # =====================================================
        summary = Text(
            "波長が変われば『見える挙動』も変わる\n"
            "Optical behavior depends on wavelength",
            font_size=20, color=WHITE,
        )
        summary.to_edge(DOWN, buff=0.4)
        self.play(FadeOut(scene_b_label), FadeIn(summary))
        self.wait(3.0)

        # 全フェードアウト
        all_objs = VGroup(
            *plates, *name_labels, *eps_labels,
            *incomings_b, metal_refl_b, glass_refl_b,
            ghost_trans, x_mark,
            bb_behavior_b, metal_behavior_b, glass_behavior_b,
            summary,
        )
        self.play(FadeOut(all_objs), run_time=1.0)
        self.wait(0.5)

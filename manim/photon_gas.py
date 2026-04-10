"""
§3 光子気体の運動論 — 光を気体のように扱う

同一シード・同一光子数で初期条件を固定し、速度（エネルギー）だけを
段階的に上げることで壁への衝突頻度が増す様子を示す。
光子が実際に箱の中を飛び回り、壁に衝突して反射する。

使い方:
    manim -pql manim/photon_gas.py PhotonGas
    manim -pqh manim/photon_gas.py PhotonGas  # 高画質
"""

import numpy as np
from manim import (
    Scene,
    Dot,
    Line,
    Square,
    Arrow,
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
    BLUE,
    RED,
    YELLOW,
    ORANGE,
    config,
)

config.background_color = "#1a1a2e"

BOX_SIZE = 4.0
HALF = BOX_SIZE / 2
N_PHOTONS = 20
SEED = 42

# 温度フェーズ: (ラベル, 速度倍率, 色, 持続時間)
TEMP_PHASES = [
    ("T = 300 K　低温 / Low", 1.0, BLUE, 5.0),
    ("T = 600 K", 1.8, ORANGE, 5.0),
    ("T = 1000 K　高温 / High", 3.0, RED, 5.0),
]

# 壁フラッシュの最大寿命（秒）
FLASH_LIFETIME = 0.15


def create_photons(speed_scale, color, box_center):
    """同一シードで光子を生成。速度倍率のみ変更。位置は箱中心基準。"""
    rng = np.random.default_rng(SEED)
    bcx, bcy = box_center[0], box_center[1]
    photons = []
    for _ in range(N_PHOTONS):
        pos = np.array([
            bcx + rng.uniform(-HALF * 0.85, HALF * 0.85),
            bcy + rng.uniform(-HALF * 0.85, HALF * 0.85),
            0.0,
        ])
        angle = rng.uniform(0, 2 * np.pi)
        base_speed = rng.uniform(2.5, 4.0) * speed_scale
        vel = np.array([
            base_speed * np.cos(angle),
            base_speed * np.sin(angle),
            0.0,
        ])
        dot = Dot(point=pos, radius=0.06, color=color)
        photons.append({"pos": pos.copy(), "vel": vel, "dot": dot})
    return photons


class PhotonGas(Scene):
    def construct(self):
        # --- 空洞（箱） ---
        box_center = np.array([-1.5, 0.0, 0.0])
        bcx, bcy = box_center[0], box_center[1]
        box = Square(
            side_length=BOX_SIZE, color=WHITE,
            stroke_width=2.5, stroke_opacity=0.7,
        )
        box.move_to(box_center)

        # 壁フラッシュ用の4辺（上下左右）
        wall_lines = {
            "top": Line(
                box_center + np.array([-HALF, HALF, 0]),
                box_center + np.array([HALF, HALF, 0]),
                stroke_width=6, color=WHITE, stroke_opacity=0,
            ),
            "bottom": Line(
                box_center + np.array([-HALF, -HALF, 0]),
                box_center + np.array([HALF, -HALF, 0]),
                stroke_width=6, color=WHITE, stroke_opacity=0,
            ),
            "left": Line(
                box_center + np.array([-HALF, -HALF, 0]),
                box_center + np.array([-HALF, HALF, 0]),
                stroke_width=6, color=WHITE, stroke_opacity=0,
            ),
            "right": Line(
                box_center + np.array([HALF, -HALF, 0]),
                box_center + np.array([HALF, HALF, 0]),
                stroke_width=6, color=WHITE, stroke_opacity=0,
            ),
        }
        for wl in wall_lines.values():
            self.add(wl)

        box_label = Text("空洞 / Cavity", font_size=20, color=WHITE)
        box_label.next_to(box, UP, buff=0.3)

        # --- 右側の説明 ---
        concept_title = Text(
            "「光の気体」\n'Photon Gas'",
            font_size=24, color=YELLOW,
        )
        concept_title.move_to(np.array([4.0, 2.8, 0.0]))

        pressure_eq = MathTex(r"P = \frac{u}{3}", font_size=36, color=YELLOW)
        pressure_eq.move_to(np.array([4.0, 1.6, 0.0]))
        pressure_note = Text(
            "光の圧力 = エネルギー密度の1/3\nRadiation pressure = u / 3",
            font_size=16, color=WHITE,
        )
        pressure_note.next_to(pressure_eq, DOWN, buff=0.3)

        # 3方向の矢印
        arrow_origin = np.array([4.0, -0.8, 0.0])
        arrow_len = 0.9
        arrows_3d = VGroup(
            Arrow(arrow_origin, arrow_origin + RIGHT * arrow_len,
                  color=RED, stroke_width=3, buff=0,
                  max_tip_length_to_length_ratio=0.2),
            Arrow(arrow_origin, arrow_origin + UP * arrow_len,
                  color=BLUE, stroke_width=3, buff=0,
                  max_tip_length_to_length_ratio=0.2),
            Arrow(arrow_origin, arrow_origin + (LEFT * 0.55 + DOWN * 0.55),
                  color="#44cc44", stroke_width=3, buff=0,
                  max_tip_length_to_length_ratio=0.2),
        )
        arrows_labels = VGroup(
            Text("x", font_size=18, color=RED).next_to(
                arrow_origin + RIGHT * arrow_len, RIGHT, buff=0.1),
            Text("y", font_size=18, color=BLUE).next_to(
                arrow_origin + UP * arrow_len, UP, buff=0.1),
            Text("z", font_size=18, color="#44cc44").next_to(
                arrow_origin + (LEFT * 0.55 + DOWN * 0.55), LEFT, buff=0.1),
        )
        dim_note = Text(
            "3次元 → 各方向に1/3ずつ\n3 dimensions → 1/3 each",
            font_size=16, color=WHITE,
        )
        dim_note.next_to(arrows_3d, DOWN, buff=0.5)

        right_panel = VGroup(
            pressure_eq, pressure_note, arrows_3d, arrows_labels, dim_note,
        )

        # --- 初期表示 ---
        self.play(Create(box), FadeIn(box_label))
        self.play(FadeIn(concept_title))
        self.wait(0.5)

        # --- 温度フェーズ ---
        temp_label = None
        prev_dots = None
        right_shown = False

        for phase_i, (label_text, speed_scale, color, duration) in enumerate(TEMP_PHASES):
            photons = create_photons(speed_scale, color, box_center)
            photon_dots = VGroup(*[p["dot"] for p in photons])

            new_label = Text(label_text, font_size=28, color=color)
            new_label.to_edge(DOWN, buff=0.5)

            # トランジション
            anims_out = []
            anims_in = [FadeIn(photon_dots), FadeIn(new_label)]
            if temp_label is not None:
                anims_out = [FadeOut(prev_dots), FadeOut(temp_label)]
            if not right_shown:
                anims_in.extend([
                    Write(pressure_eq), FadeIn(pressure_note),
                    FadeIn(arrows_3d), FadeIn(arrows_labels), FadeIn(dim_note),
                ])
                right_shown = True

            if anims_out:
                self.play(*anims_out, run_time=0.4)
            self.play(*anims_in, run_time=0.8)

            temp_label = new_label
            prev_dots = photon_dots

            # 衝突頻度カウンター
            state = {"hits": 0, "elapsed": 0.0}
            # 壁フラッシュのタイマー: 各壁の残り発光時間
            flash_state = {"top": 0.0, "bottom": 0.0, "left": 0.0, "right": 0.0}

            rate_text = Text(
                "衝突頻度 / Hit rate: 0 /s", font_size=18, color=color,
            )
            rate_text.next_to(box, DOWN, buff=0.3)
            self.add(rate_text)

            wall_limit = HALF * 0.92

            # 物理演算updater（最初の光子Dotに付与し全体を駆動）
            def make_physics_updater(plist, st, rt, col, cx, cy, fl_st, wl):
                def updater(mob, dt):
                    if dt == 0:
                        return
                    st["elapsed"] += dt

                    # 壁フラッシュの減衰
                    for side in fl_st:
                        if fl_st[side] > 0:
                            fl_st[side] = max(0, fl_st[side] - dt)
                            wl[side].set_stroke(
                                color=col,
                                opacity=fl_st[side] / FLASH_LIFETIME,
                            )

                    for p in plist:
                        p["pos"] += p["vel"] * dt
                        if p["pos"][0] > cx + wall_limit:
                            p["pos"][0] = cx + wall_limit
                            p["vel"][0] *= -1
                            st["hits"] += 1
                            fl_st["right"] = FLASH_LIFETIME
                        elif p["pos"][0] < cx - wall_limit:
                            p["pos"][0] = cx - wall_limit
                            p["vel"][0] *= -1
                            st["hits"] += 1
                            fl_st["left"] = FLASH_LIFETIME
                        if p["pos"][1] > cy + wall_limit:
                            p["pos"][1] = cy + wall_limit
                            p["vel"][1] *= -1
                            st["hits"] += 1
                            fl_st["top"] = FLASH_LIFETIME
                        elif p["pos"][1] < cy - wall_limit:
                            p["pos"][1] = cy - wall_limit
                            p["vel"][1] *= -1
                            st["hits"] += 1
                            fl_st["bottom"] = FLASH_LIFETIME

                    # 自分（最初の光子）の位置を更新
                    mob.move_to(plist[0]["pos"])

                    if st["elapsed"] > 0.1:
                        rate = st["hits"] / st["elapsed"]
                        new_rt = Text(
                            f"衝突頻度 / Hit rate: {rate:.0f} /s",
                            font_size=18, color=col,
                        )
                        new_rt.next_to(
                            cx * RIGHT + cy * UP + DOWN * (HALF + 0.3),
                            DOWN, buff=0,
                        )
                        rt.become(new_rt)
                return updater

            # 各光子Dotに自身の位置追従updaterを付与
            def make_dot_updater(pdata):
                def updater(mob, dt):
                    mob.move_to(pdata["pos"])
                return updater

            # 最初の光子: 物理演算 + 自身の位置更新
            photons[0]["dot"].add_updater(
                make_physics_updater(
                    photons, state, rate_text, color,
                    bcx, bcy, flash_state, wall_lines,
                )
            )
            # 残りの光子: 位置追従のみ
            for p in photons[1:]:
                p["dot"].add_updater(make_dot_updater(p))

            self.wait(duration, frozen_frame=False)

            for p in photons:
                p["dot"].clear_updaters()
            self.remove(rate_text)

            # フラッシュをリセット
            for wl in wall_lines.values():
                wl.set_stroke(opacity=0)

        # --- 終了 ---
        self.wait(1)
        all_objects = VGroup(
            box, box_label, concept_title, right_panel,
            prev_dots, temp_label,
        )
        self.play(FadeOut(all_objects))
        self.wait(0.5)

import numpy as np
from manim import *
from manim_slides import Slide

NL_TICK_H = 0.12
NL_LABEL_OFFSET = 0.32

def render_text(line):
    return Text(f"• {line}", font_size=28)
    
def render_paragraph(*lines):
    lines = [f"• {lines[i]}" if i == 0 else f"    {lines[i]}" for i in range(len(lines))]
    return Paragraph(*lines, font_size=28, alignment="left")

class Presentation(Slide):
    def construct(self):
        self.title_slide()
        self.motivations()
        self.addition_slide()
        self.multiplication_slide()
        self.complex_recap()
        self.complex_plane_slide()
        self.summary()
        self.phasor_slide()

    # -------------------------------------------------------------------------
    # Slides
    # -------------------------------------------------------------------------

    def title_slide(self):
        title = Text("Complex counting", font_size=56)
        subtitle = Text("Lachlan Jones", font_size=32, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.5)

        self.add(title)
        self.play(FadeIn(subtitle, shift=UP * 0.3))
        self.next_slide()
        self.clear_slide()
        
    def motivations(self):
        heading = Text("Motivations", font_size=42)
        heading.to_corner(UL, buff=0.5)

        points1 = [
            render_paragraph(
                "About me: I have a background in Mathematics, with an area of interest in",
                "contemporary abstract algebra"
            ),
            render_text("Complex numbers are integral to modern algebra"),
            render_paragraph(
                'However, they are often dismissed by non-mathematicians as being "not real" ',
                'or non-practical'
            ),
            render_paragraph(
                "This talk aims to present complex numbers in a novel way,", 
                "and hopefully demonstrate the foundations for usefulness in practical applications"
            )
        ]
        bullets1 = VGroup(
            *points1,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        bullets1.next_to(heading, DOWN, buff=0.6)
        bullets1.to_edge(LEFT, buff=1.0)

        self.add(heading)
        for bullet in bullets1:
            self.play(FadeIn(bullet, shift=RIGHT * 0.3))
            self.next_slide()
        
        self.play(FadeOut(bullets1))
        
        points2 = [
            render_text("To start, I want to return to the basics: the number line"),
            render_text("Let's use it to help visualise multiplication and addition")
        ]
        bullets2 = VGroup(
            *points2,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        bullets2.next_to(heading, DOWN, buff=0.6)
        bullets2.to_edge(LEFT, buff=1.0)

        self.add(heading)
        for bullet in bullets2:
            self.play(FadeIn(bullet, shift=RIGHT * 0.3))
            self.next_slide()
        
        self.clear_slide()

    def addition_slide(self):
        unit = 0.85
        delta = 2
        integers = self._nl_visible_integers(unit, left_pad=delta)

        title = Text("Background: Addition", font_size=42)
        title.to_corner(UL, buff=0.5)
        self.add(title)

        top_y = 0.8
        sep = 2.0

        top_text = Text("Example: x + 2", font_size=28)
        top_text.to_edge(LEFT, buff=1.0)
        top_text.set_y(2)
        self.play(FadeIn(top_text))
        self.next_slide()

        axis, ticks, labels = self._nl_create(integers, unit)
        axis.shift(UP * top_y)
        ticks.shift(UP * top_y)
        labels.shift(UP * top_y)
        blue_dot = Dot(np.array([0, top_y, 0]), color=BLUE, radius=0.1)
        red_dot = Dot(np.array([1 * unit, top_y, 0]), color=RED, radius=0.1)
        self._nl_show(axis, ticks, labels)
        self.play(FadeIn(blue_dot), FadeIn(red_dot))
        self.next_slide()

        self.play(red_dot.animate.move_to(np.array([(1 + delta) * unit, top_y, 0])))
        self.next_slide()

        axis2 = axis.copy()
        ticks2 = ticks.copy()
        labels2 = labels.copy()
        blue_dot2 = Dot(np.array([0, top_y, 0]), color=BLUE, radius=0.1)
        red_dot2 = Dot(np.array([1 * unit, top_y, 0]), color=RED, radius=0.1)
        self.play(
            axis2.animate.shift(DOWN * sep),
            ticks2.animate.shift(DOWN * sep),
            labels2.animate.shift(DOWN * sep),
            blue_dot2.animate.shift(DOWN * sep),
            red_dot2.animate.shift(DOWN * sep),
        )
        self.next_slide()

        self._nl_transform_labels(labels2, integers, lambda x: x + delta)
        self.next_slide()

        self._nl_translate(axis2, ticks2, labels2, delta, unit, blue_dot2, red_dot2)
        self.next_slide()

        bottom_text = Text("We can think of addition as translating the number line", font_size=28)
        bottom_text.to_edge(LEFT, buff=1.0)
        bottom_text.set_y(-2.8)
        self.play(FadeIn(bottom_text))
        self.next_slide()

        self.clear_slide()

    def multiplication_slide(self):
        unit = 1.0
        integers = self._nl_visible_integers(unit)
        factor = 3

        title = Text("Background: Multiplication", font_size=42)
        title.to_corner(UL, buff=0.5)
        self.add(title)

        top_y = 0.8
        sep = 2.0

        top_text = Text("Example: x × 3", font_size=28)
        top_text.to_edge(LEFT, buff=1.0)
        top_text.set_y(2)
        self.play(FadeIn(top_text))
        self.next_slide()

        axis, ticks, labels = self._nl_create(integers, unit)
        axis.shift(UP * top_y)
        ticks.shift(UP * top_y)
        labels.shift(UP * top_y)
        blue_dot = Dot(np.array([0, top_y, 0]), color=BLUE, radius=0.1)
        red_dot = Dot(np.array([1 * unit, top_y, 0]), color=RED, radius=0.1)
        self._nl_show(axis, ticks, labels)
        self.play(FadeIn(blue_dot), FadeIn(red_dot))
        self.next_slide()

        self.play(red_dot.animate.move_to(np.array([factor * unit, top_y, 0])))
        self.next_slide()

        axis2 = axis.copy()
        ticks2 = ticks.copy()
        labels2 = labels.copy()
        blue_dot2 = Dot(np.array([0, top_y, 0]), color=BLUE, radius=0.1)
        red_dot2 = Dot(np.array([1 * unit, top_y, 0]), color=RED, radius=0.1)
        self.play(
            axis2.animate.shift(DOWN * sep),
            ticks2.animate.shift(DOWN * sep),
            labels2.animate.shift(DOWN * sep),
            blue_dot2.animate.shift(DOWN * sep),
            red_dot2.animate.shift(DOWN * sep),
        )
        self.next_slide()

        self._nl_transform_labels(labels2, integers, lambda x: x * factor)
        self.next_slide()

        self._nl_scale(axis2, ticks2, labels2, integers, factor, unit,
                       extras=[(blue_dot2, 0), (red_dot2, 1 * factor * unit)])
        self.next_slide()

        bottom_text = Text("We can think of multiplication as scaling the number line", font_size=28)
        bottom_text.to_edge(LEFT, buff=1.0)
        bottom_text.set_y(-2.8)
        self.play(FadeIn(bottom_text))
        self.next_slide()

        self.clear_slide()

    def complex_recap(self):
        heading = Text("Recap (or introduction): complex numbers", font_size=42)
        heading.to_corner(UL, buff=0.5)

        points1 = [
            render_text("Regularly, we can't take square roots of negative numbers"),
            render_text('We get the imaginary constant "i" if we choose to ignore this'),
            render_text("Let's set i = √-1, and see what happens when we calculate some powers:"),
            Text("i⁰ = 1", font_size=32),
            Text("i¹ = i", font_size=32),
            Text("i² = i × i = √-1 × √-1 = -1", font_size=32),
            Text("i³ = i² × i = -1 × i = -i", font_size=32),
            Text("i⁴ = i³ × i = -i × i = -(i²) = 1", font_size=32),
        ]
        bullets1 = VGroup(
            *points1,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        bullets1.next_to(heading, DOWN, buff=0.6)
        bullets1.to_edge(LEFT, buff=1.0)

        self.add(heading)
        for bullet in bullets1:
            self.play(FadeIn(bullet, shift=RIGHT * 0.3))
            self.next_slide()
        
        self.play(FadeOut(bullets1))
        
        points2 = [
            render_text("We can see that powers of i have a cyclic structure to them"),
            render_text("How does multiplying by i apply to the number line?...")
        ]
        bullets2 = VGroup(
            *points2,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        bullets2.next_to(heading, DOWN, buff=0.6)
        bullets2.to_edge(LEFT, buff=1.0)

        self.add(heading)
        for bullet in bullets2:
            self.play(FadeIn(bullet, shift=RIGHT * 0.3))
            self.next_slide()
        
        self.clear_slide()

    def complex_plane_slide(self):
        unit = 1.0
        half = config.frame_height / 2 - 0.3
        half_w = config.frame_width / 2 - 0.3
        n_max = int(half / unit)
        n_max_w = int(half_w / unit)
        integers = list(range(-n_max, n_max + 1))
        im_integers = [n for n in integers if n != 0]
        zero_idx = integers.index(0)
        outer_integers = [i for i in range(-n_max_w, n_max_w + 1) if abs(i) > n_max]

        title_line1 = Text("Multiplication by i:", font_size=42)
        title_line1.to_corner(UL, buff=0.5)
        title_line1.set_z_index(2)
        title_line2 = Text("the Number Line", font_size=36)
        title_line2.next_to(title_line1, DOWN, buff=0.1, aligned_edge=LEFT)
        title_line2.set_z_index(2)
        self.add(title_line1, title_line2)

        axis = DoubleArrow(
            LEFT * half_w, RIGHT * half_w,
            color=WHITE, stroke_width=2, tip_length=0.2, buff=0,
        )
        inner_ticks = VGroup(*[
            Line(np.array([i * unit, -NL_TICK_H, 0]), np.array([i * unit, NL_TICK_H, 0]),
                 color=WHITE, stroke_width=2)
            for i in integers
        ])
        outer_ticks = VGroup(*[
            Line(np.array([i * unit, -NL_TICK_H, 0]), np.array([i * unit, NL_TICK_H, 0]),
                 color=WHITE, stroke_width=2)
            for i in outer_integers
        ])
        outer_labels = VGroup(*[
            Text(str(i), font_size=24).move_to(np.array([i * unit, -NL_LABEL_OFFSET, 0]))
            for i in outer_integers
        ])
        labels = VGroup(*[
            Text(str(i), font_size=24).move_to(np.array([i * unit, -NL_LABEL_OFFSET, 0]))
            for i in integers
        ])
        self.play(Create(axis), Create(inner_ticks), Create(outer_ticks), Write(labels), Write(outer_labels))
        self.next_slide()

        # --- Naive phase: show what ×i does on the number line ---
        self.play(
            *self._nl_build_label_transforms(labels, integers, self._imag_str),
            *self._nl_build_label_transforms(outer_labels, outer_integers, self._imag_str),
        )
        self.next_slide()

        self.play(
            *self._nl_build_label_transforms(labels, integers, lambda n: str(-n)),
            *self._nl_build_label_transforms(outer_labels, outer_integers, lambda n: str(-n)),
        )
        self.next_slide()

        self.play(
            *self._nl_build_label_transforms(labels, integers, lambda n: self._imag_str(-n)),
            *self._nl_build_label_transforms(outer_labels, outer_integers, lambda n: self._imag_str(-n)),
        )
        self.next_slide()

        self.play(
            *self._nl_build_label_transforms(labels, integers, lambda n: str(n)),
            *self._nl_build_label_transforms(outer_labels, outer_integers, lambda n: str(n)),
        )
        self.next_slide()

        # --- Transition: number line → complex plane ---
        new_title_line2 = Text("the Complex Plane", font_size=36)
        new_title_line2.next_to(title_line1, DOWN, buff=0.1, aligned_edge=LEFT)
        new_title_line2.set_z_index(2)
        self.play(Transform(title_line2, new_title_line2))

        im_axis = DoubleArrow(
            DOWN * half, UP * half,
            color=WHITE, stroke_width=2, tip_length=0.2, buff=0,
        )
        im_ticks = VGroup(*[
            Line(np.array([-NL_TICK_H, n * unit, 0]), np.array([NL_TICK_H, n * unit, 0]),
                 color=WHITE, stroke_width=2)
            for n in im_integers
        ])
        im_labels = VGroup(*[
            Text(self._imag_str(n), font_size=24).move_to(np.array([NL_LABEL_OFFSET, n * unit, 0]))
            for n in im_integers
        ])
        small_axis = DoubleArrow(
            LEFT * half, RIGHT * half,
            color=WHITE, stroke_width=2, tip_length=0.2, buff=0,
        )
        re_label = Text("Re", font_size=24).move_to(np.array([half + 0.4, 0, 0]))
        im_label = Text("Im", font_size=24).move_to(np.array([0.4, half - 0.1, 0]))

        self.play(labels[zero_idx].animate.move_to(np.array([NL_LABEL_OFFSET, -NL_LABEL_OFFSET, 0])))
        self.play(
            Create(im_axis), Create(im_ticks), Write(im_labels),
            Transform(axis, small_axis),
            FadeOut(outer_ticks),
            FadeOut(outer_labels),
        )
        self.play(Write(re_label), Write(im_label))

        blue_dot = Dot(np.array([0, 0, 0]), color=BLUE, radius=0.1)
        red_dot = Dot(np.array([unit, 0, 0]), color=RED, radius=0.1)
        blue_dot.set_z_index(1)
        red_dot.set_z_index(1)
        self.play(FadeIn(blue_dot), FadeIn(red_dot))
        self.next_slide()

        # --- Complex plane phase: rotate through ×i, ×i², ×i³, ×i⁴ ---
        rotating = VGroup(axis, inner_ticks, im_axis, im_ticks, red_dot, labels, im_labels)

        def straighten_labels():
            return [lbl.animate.rotate(-PI / 2) for lbl in [*labels, *im_labels]]

        # ×i
        self.play(
            *self._nl_build_label_transforms(labels, integers, self._imag_str),
            *self._nl_build_label_transforms(im_labels, im_integers, lambda n: str(-n)),
        )
        self.next_slide()
        self.play(Rotate(rotating, PI / 2, about_point=ORIGIN))
        self.play(*straighten_labels())
        self.next_slide()

        # ×i² = -1
        self.play(
            *self._nl_build_label_transforms(labels, integers, lambda n: str(-n)),
            *self._nl_build_label_transforms(im_labels, im_integers, lambda n: self._imag_str(-n)),
        )
        self.next_slide()
        self.play(Rotate(rotating, PI / 2, about_point=ORIGIN))
        self.play(*straighten_labels())
        self.next_slide()

        # ×i³ = -i
        self.play(
            *self._nl_build_label_transforms(labels, integers, lambda n: self._imag_str(-n)),
            *self._nl_build_label_transforms(im_labels, im_integers, lambda n: str(n)),
        )
        self.next_slide()
        self.play(Rotate(rotating, PI / 2, about_point=ORIGIN))
        self.play(*straighten_labels())
        self.next_slide()

        # ×i⁴ = 1
        self.play(
            *self._nl_build_label_transforms(labels, integers, lambda n: str(n)),
            *self._nl_build_label_transforms(im_labels, im_integers, self._imag_str),
        )
        self.next_slide()
        self.play(Rotate(rotating, PI / 2, about_point=ORIGIN))
        self.play(*straighten_labels())
        self.next_slide()

        bottom_text = Paragraph(
            "We can think of multiplication", 
            "by i as rotating the complex plane", 
            font_size=28, 
            alignment="left"
        )
        bottom_text.to_edge(LEFT, buff=0.5)
        bottom_text.set_y(-2.8)
        self.play(FadeIn(bottom_text))
        self.next_slide()

        self.clear_slide()

    def phasor_slide(self):
        unit = 0.85  # scene units per grid unit (y-scale)
        modulus = 2  # phasor modulus (radius in units)
        hw = config.frame_width / 4  # half-panel centre offset
        max_r = 3
        vert_shift = -0.5  # shift plots down to clear the title

        title = Text("Appendix: Phasors", font_size=42)
        title.to_corner(UL, buff=0.5)
        self.add(title)

        # --- Phase 1: Cartesian (left) | Polar (right) ---
        cartesian = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-4, 4, 1],
            x_length=config.frame_width / 2,
            y_length=6.0,
            background_line_style={"stroke_color": BLUE_E, "stroke_width": 1, "stroke_opacity": 0.5},
        )
        cartesian.shift(LEFT * hw + DOWN * abs(vert_shift))

        polar_grid = self._make_polar_grid(max_r=max_r, unit=unit)
        re_lbl_p = Text("Re", font_size=20, color=GRAY).move_to(np.array([max_r * unit + 0.35, 0, 0]))
        im_lbl_p = Text("Im", font_size=20, color=GRAY).move_to(np.array([0.35, max_r * unit + 0.1, 0]))
        polar_full = VGroup(polar_grid, re_lbl_p, im_lbl_p)
        polar_full.shift(RIGHT * hw + DOWN * abs(vert_shift))

        self.play(FadeIn(cartesian))
        self.next_slide()
        self.play(FadeIn(polar_full))
        self.next_slide()

        # --- Phase 2: Centre polar, phasor rotates one full turn ---
        self.play(FadeOut(cartesian), polar_full.animate.shift(LEFT * hw))
        # polar_full now at (0, vert_shift)

        p2_center = np.array([0, vert_shift, 0])
        angle_tracker = ValueTracker(0)

        r = modulus * unit  # phasor tip distance in scene units
        phasor = always_redraw(lambda: Arrow(
            p2_center,
            p2_center + r * np.array([np.cos(angle_tracker.get_value()), np.sin(angle_tracker.get_value()), 0]),
            buff=0, color=YELLOW, max_tip_length_to_length_ratio=0.15, stroke_width=3,
        ))
        self.add(phasor)
        self.play(angle_tracker.animate.set_value(2 * PI), run_time=4, rate_func=linear)
        self.next_slide()

        # --- Phase 3: Polar left, sine wave right ---
        self.remove(phasor)

        sine_x_len = config.frame_width / 2 - 1.0
        sine_axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-modulus * 1.5, modulus * 1.5, 1],
            x_length=sine_x_len,
            y_length=modulus * 3 * unit,  # y-scale = y_length / y_range_width = unit, matching phasor
            axis_config={"stroke_width": 2},
        )
        sine_axes.shift(RIGHT * hw + DOWN * abs(vert_shift))

        theta_lbl = Text("θ", font_size=22).next_to(sine_axes.x_axis, RIGHT, buff=0.15)
        imz_lbl = Text("Im(z)", font_size=20).next_to(sine_axes.y_axis, UP, buff=0.1)

        # Static arrow at θ=0 so it can animate during the polar group shift
        static_phasor = Arrow(
            p2_center, p2_center + r * RIGHT,
            buff=0, color=YELLOW, max_tip_length_to_length_ratio=0.15, stroke_width=3,
        )
        self.add(static_phasor)

        self.play(
            polar_full.animate.shift(LEFT * hw),
            static_phasor.animate.shift(LEFT * hw),
            Create(sine_axes),
            Write(theta_lbl),
            Write(imz_lbl),
        )
        self.remove(static_phasor)

        # polar_full now at (-hw, vert_shift)
        polar_center = np.array([-hw, vert_shift, 0])
        angle_tracker.set_value(0)

        phasor = always_redraw(lambda: Arrow(
            polar_center,
            polar_center + r * np.array([np.cos(angle_tracker.get_value()), np.sin(angle_tracker.get_value()), 0]),
            buff=0, color=YELLOW, max_tip_length_to_length_ratio=0.15, stroke_width=3,
        ))

        phasor_tip = Dot(polar_center + r * RIGHT, color=YELLOW, radius=0.07)
        phasor_tip.add_updater(lambda m: m.move_to(
            polar_center + r * np.array([np.cos(angle_tracker.get_value()), np.sin(angle_tracker.get_value()), 0])
        ))

        x_right_edge = sine_axes.c2p(2 * PI, 0)[0]
        x_left_edge = sine_axes.c2p(0, 0)[0]
        x_len = x_right_edge - x_left_edge

        x_per_rad = x_len / (2 * PI)  # consistent x-scale in both phases

        # Dot at wave tip: tracks left→right during first rotation, then stays at right edge
        sine_dot = Dot(np.array([x_left_edge, vert_shift, 0]), color=GREEN, radius=0.07)
        sine_dot.add_updater(lambda m: m.move_to(np.array([
            x_left_edge + min(angle_tracker.get_value(), 2 * PI) * x_per_rad,
            vert_shift + modulus * unit * np.sin(angle_tracker.get_value()),
            0,
        ])))

        # First rotation: wave grows left→right at a fixed x-scale.
        # Subsequent rotations: full-width sliding window, old values scroll off the left.
        def get_wave():
            theta = angle_tracker.get_value()
            if theta < 0.01:
                return VMobject()
            if theta < 2 * PI:
                t_start, t_end = 0.0, theta
                def x_of(t): return x_left_edge + t * x_per_rad
            else:
                t_start, t_end = theta - 2 * PI, theta
                def x_of(t): return x_left_edge + (t - t_start) * x_per_rad
            n_pts = 80
            points = np.array([
                [x_of(t_start + i / (n_pts - 1) * (t_end - t_start)),
                 vert_shift + modulus * unit * np.sin(t_start + i / (n_pts - 1) * (t_end - t_start)),
                 0]
                for i in range(n_pts)
            ])
            mob = VMobject(stroke_color=GREEN, stroke_width=2)
            mob.set_points_as_corners(points)
            return mob

        sine_wave = always_redraw(get_wave)

        connector = always_redraw(lambda: DashedLine(
            phasor_tip.get_center(),
            sine_dot.get_center(),
            dash_length=0.08, color=YELLOW_A, stroke_width=1.5,
        ))

        def get_im_proj():
            tip = phasor_tip.get_center()
            foot = np.array([tip[0], polar_center[1], 0])
            if np.linalg.norm(tip - foot) < 0.05:
                return VMobject()
            return DashedLine(tip, foot, dash_length=0.08, color=GRAY, stroke_width=1)

        im_proj = always_redraw(get_im_proj)

        n_rotations = 3
        self.add(phasor, phasor_tip, sine_dot, sine_wave, connector, im_proj)
        self.play(
            angle_tracker.animate.set_value(n_rotations * 2 * PI),
            run_time=n_rotations * 5,
            rate_func=linear,
        )
        self.next_slide()

        self.clear_slide()

    def summary(self):
        heading = Text("Why does this matter?", font_size=42)
        heading.to_corner(UL, buff=0.5)

        points = [
            render_paragraph(
                "Addition, mutliplication and mutliplication by i geometrically",
                "correspond to translation, scaling and rotation"
            ),
            render_paragraph(
                "These three operations give a complete description of any",
                "geometric transformation you may want to do on a 2D plane"
            ),
            render_text("We've turned algebra into geometry!"),
            render_paragraph(
                "Moreover, we can also turn geometry into algebra,",
                "which can make certain problems easier and more elegant"
            ),
            render_paragraph(
                "This is only possible because we included complex numbers,",
                "not just real numbers"
            )
        ]
        bullets = VGroup(
            *points,
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        bullets.next_to(heading, DOWN, buff=0.6)
        bullets.to_edge(LEFT, buff=1.0)

        self.add(heading)
        for bullet in bullets:
            self.play(FadeIn(bullet, shift=RIGHT * 0.3))
            self.next_slide()
        
        self.clear_slide()

    # -------------------------------------------------------------------------
    # Number line helpers
    # -------------------------------------------------------------------------

    def _nl_visible_integers(self, unit, left_pad=0, right_pad=0):
        half_w = config.frame_width / 2 - 0.3
        n = int(half_w / unit)
        return list(range(-n - left_pad, n + right_pad + 1))

    def _nl_create(self, integers, unit):
        half_w = config.frame_width / 2 - 0.3
        axis = DoubleArrow(
            LEFT * half_w, RIGHT * half_w,
            color=WHITE,
            stroke_width=2,
            tip_length=0.2,
            buff=0,
        )
        ticks = VGroup(*[
            Line(
                np.array([i * unit, -NL_TICK_H, 0]),
                np.array([i * unit,  NL_TICK_H, 0]),
                color=WHITE,
                stroke_width=2,
            )
            for i in integers
        ])
        labels = VGroup(*[
            Text(str(i), font_size=24).move_to(np.array([i * unit, -NL_LABEL_OFFSET, 0]))
            for i in integers
        ])
        return axis, ticks, labels

    def _nl_show(self, axis, ticks, labels):
        self.play(Create(axis), Create(ticks), Write(labels))

    def _nl_build_label_transforms(self, labels, integers, func):
        new_labels = VGroup(*[
            Text(str(func(i)), font_size=24).move_to(lbl.get_center())
            for i, lbl in zip(integers, labels)
        ])
        return [Transform(lbl, new_lbl) for lbl, new_lbl in zip(labels, new_labels)]

    def _nl_transform_labels(self, labels, integers, func, extra_anims=()):
        self.play(*self._nl_build_label_transforms(labels, integers, func), *extra_anims)

    def _nl_translate(self, _axis, ticks, labels, delta, unit, *extras):
        # Axis stays fixed; ticks, labels, and any extras slide together
        self.play(VGroup(ticks, labels, *extras).animate.shift(RIGHT * delta * unit))

    def _nl_scale(self, _axis, ticks, labels, integers, factor, unit, extras=()):
        # Axis stays fixed; ticks and labels reposition to scaled coordinates.
        # Use current y so this works on shifted (non-centred) number lines.
        tick_y = ticks[0].get_center()[1]
        label_y = labels[0].get_center()[1]
        anims = []
        for tick, label, i in zip(ticks, labels, integers):
            new_x = i * factor * unit
            anims.append(tick.animate.move_to(np.array([new_x, tick_y, 0])))
            anims.append(label.animate.move_to(np.array([new_x, label_y, 0])))
        for mob, new_x in extras:
            anims.append(mob.animate.move_to(np.array([new_x, mob.get_center()[1], 0])))
        self.play(*anims)

    def _imag_str(self, n):
        if n == 0:
            return "0"
        if n == 1:
            return "i"
        if n == -1:
            return "-i"
        return f"{n}i"

    # -------------------------------------------------------------------------
    # Helpers
    # -------------------------------------------------------------------------

    def _make_polar_grid(self, max_r, unit):
        group = VGroup()
        for r in range(1, max_r + 1):
            group.add(Circle(radius=r * unit, color=BLUE_E, stroke_width=1))
        for deg in range(0, 180, 30):
            ang = deg * DEGREES
            d = max_r * unit
            group.add(Line(
                -d * np.array([np.cos(ang), np.sin(ang), 0]),
                d * np.array([np.cos(ang), np.sin(ang), 0]),
                color=BLUE_E, stroke_width=1,
            ))
        group.add(
            Line(LEFT * max_r * unit, RIGHT * max_r * unit, color=WHITE, stroke_width=2),
            Line(DOWN * max_r * unit, UP * max_r * unit, color=WHITE, stroke_width=2),
        )
        return group

    def clear_slide(self):
        self.play(FadeOut(*self.mobjects))

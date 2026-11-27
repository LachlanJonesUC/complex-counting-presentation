from manim import *
from manim_slides import Slide


class Presentation(Slide):
    def construct(self):
        self.title_slide()
        self.content_slide()

    # -------------------------------------------------------------------------
    # Slides
    # -------------------------------------------------------------------------

    def title_slide(self):
        title = Text("Presentation Title", font_size=56)
        subtitle = Text("Subtitle", font_size=32, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.5)

        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP * 0.3))
        self.next_slide()
        self.clear_slide()

    def content_slide(self):
        heading = Text("Section Title", font_size=42)
        heading.to_edge(UP, buff=0.8)
        underline = Line(LEFT * 5, RIGHT * 5, color=BLUE)
        underline.next_to(heading, DOWN, buff=0.2)

        points = [
            "First point",
            "Second point",
            "Third point",
        ]
        bullets = VGroup(*[
            Text(f"• {p}", font_size=28) for p in points
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        bullets.next_to(underline, DOWN, buff=0.6)
        bullets.to_edge(LEFT, buff=1.0)

        self.play(Write(heading), Create(underline))
        for bullet in bullets:
            self.play(FadeIn(bullet, shift=RIGHT * 0.3))
            self.next_slide()
        self.clear_slide()

    # -------------------------------------------------------------------------
    # Helpers
    # -------------------------------------------------------------------------

    def clear_slide(self):
        self.play(FadeOut(*self.mobjects))

"""
Manim Scene: Introduction to Integrals
Basic introduction to what integrals represent
"""

from manim import *
import numpy as np


class IntegralIntro(Scene):
    def construct(self):
        # Configuration
        a, b = 0, 4
        def f(x):
            return 0.5 * np.sin(x) + 2.5
        
        # Title
        title = MathTex(r"\text{What is an Integral?}").scale(0.9).to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=0.2*DOWN))
        self.wait(0.3)
        
        # Create axes
        axes = Axes(
            x_range=[-0.5, 6.5, 1],
            y_range=[0, 5, 1],
            x_length=10,
            y_length=5.0,
            axis_config={"include_numbers": True, "font_size": 24},
            tips=False,
        ).shift(UP * 0.3)
        
        labels = axes.get_axis_labels(x_label=MathTex("x"), y_label=MathTex("f(x)"))
        
        self.play(Create(axes), Write(labels))
        self.wait(0.2)
        
        # Plot function
        graph = axes.plot(f, x_range=[0, 6], color=BLUE, stroke_width=3)
        f_label = MathTex("f(x)").next_to(axes.c2p(5.8, f(5.8)), UP).set_color(BLUE)
        
        self.play(Create(graph), FadeIn(f_label, shift=0.2*UP))
        self.wait(0.3)
        
        # Mark interval [a, b]
        brace_a = MathTex("a").next_to(axes.c2p(a, 0), DOWN)
        brace_b = MathTex("b").next_to(axes.c2p(b, 0), DOWN)
        ab_line = Line(axes.c2p(a, 0), axes.c2p(b, 0)).set_stroke(width=6).set_opacity(0.15)
        
        self.play(Create(ab_line))
        self.play(FadeIn(brace_a), FadeIn(brace_b))
        self.wait(0.2)
        
        # Shade area
        area = axes.get_area(graph, x_range=[a, b], color=YELLOW, opacity=0.5)
        self.play(FadeIn(area))
        self.wait(0.5)
        
        # Show integral notation
        integral_tex = MathTex(
            r"\text{Area under } f \text{ on }[a,b] = \int_a^b f(x)\,dx"
        ).scale(0.75).to_edge(DOWN, buff=0.4)
        self.play(Write(integral_tex))
        self.wait(2)


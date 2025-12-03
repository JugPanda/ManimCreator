"""
Manim Scene: Riemann Sums
Explains integrals through Riemann sum approximations
"""

from manim import *
import numpy as np


class RiemannSums(Scene):
    def construct(self):
        # Configuration
        a, b = 1, 5
        def f(x):
            return 0.3 * (x - 2)**2 + 1.5
        
        # Title
        title = MathTex(r"\text{Riemann Sums: Approximating Integrals}").scale(0.85).to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=0.2*DOWN))
        self.wait(0.3)
        
        # Create axes
        axes = Axes(
            x_range=[0, 6, 1],
            y_range=[0, 5, 1],
            x_length=10,
            y_length=5.5,
            axis_config={"include_numbers": True, "font_size": 24},
            tips=False,
        ).shift(DOWN * 0.2)
        
        x_label = MathTex("x").next_to(axes.x_axis.get_end(), DOWN, buff=0.2)
        y_label = MathTex("f(x)").next_to(axes.y_axis.get_end(), LEFT, buff=0.2)
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.wait(0.2)
        
        # Plot function
        graph = axes.plot(f, x_range=[0, 6], color=BLUE, stroke_width=3)
        graph_label = MathTex("f(x)").set_color(BLUE).scale(0.7)
        graph_label.next_to(axes.c2p(5.5, f(5.5)), UP, buff=0.1)
        
        self.play(Create(graph), FadeIn(graph_label, shift=0.1*UP))
        self.wait(0.3)
        
        # Mark interval [a, b]
        a_point = axes.c2p(a, 0)
        b_point = axes.c2p(b, 0)
        a_label = MathTex("a").scale(0.7).next_to(a_point, DOWN, buff=0.15)
        b_label = MathTex("b").scale(0.7).next_to(b_point, DOWN, buff=0.15)
        
        line_a = DashedLine(a_point, axes.c2p(a, f(a)), dash_length=0.08, color=YELLOW)
        line_b = DashedLine(b_point, axes.c2p(b, f(b)), dash_length=0.08, color=YELLOW)
        
        self.play(Create(line_a), Create(line_b), FadeIn(a_label), FadeIn(b_label))
        self.wait(0.3)
        
        # Show area
        area = axes.get_area(graph, x_range=[a, b], color=YELLOW, opacity=0.4)
        self.play(FadeIn(area))
        self.wait(0.5)
        
        # Show integral notation
        integral_text = MathTex(r"\int_a^b f(x)\,dx").scale(0.8).to_edge(DOWN, buff=0.4)
        self.play(Write(integral_text))
        self.wait(0.5)
        
        # Remove exact area and show rectangles
        self.play(FadeOut(area, shift=0.2*UP))
        
        # Create Riemann rectangles
        def create_rectangles(n, method="midpoint", color=TEAL):
            dx = (b - a) / n
            rects = VGroup()
            for i in range(n):
                x_left = a + i * dx
                x_right = a + (i + 1) * dx
                if method == "midpoint":
                    sample_x = (x_left + x_right) / 2
                elif method == "left":
                    sample_x = x_left
                else:
                    sample_x = x_right
                
                height = f(sample_x)
                p0 = axes.c2p(x_left, 0)
                p1 = axes.c2p(x_right, 0)
                p2 = axes.c2p(x_right, height)
                p3 = axes.c2p(x_left, height)
                rect = Polygon(p0, p1, p2, p3, stroke_width=1.5, stroke_color=color)
                rect.set_fill(color, opacity=0.4)
                rects.add(rect)
            return rects
        
        # Show progression: n=4, 8, 16
        n_values = [4, 8, 16]
        colors = [TEAL, GREEN, PURPLE]
        
        for n, color in zip(n_values, colors):
            rects = create_rectangles(n, method="midpoint", color=color)
            approx_text = MathTex(
                f"n = {n}: \\quad \\sum_{{i=1}}^{{{n}}} f(x_i^*) \\Delta x"
            ).scale(0.65).to_edge(DOWN, buff=0.4)
            
            if n == 4:
                self.play(FadeIn(rects, lag_ratio=0.1), Transform(integral_text, approx_text))
            else:
                self.play(ReplacementTransform(prev_rects, rects), Transform(integral_text, approx_text))
            prev_rects = rects
            self.wait(0.8)
        
        # Show limit
        limit_text = MathTex(
            r"\int_a^b f(x)\,dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i^*) \Delta x"
        ).scale(0.75).to_edge(DOWN, buff=0.4)
        
        self.play(Transform(integral_text, limit_text))
        self.wait(1.5)
        
        # Final: show exact area again
        exact_area = axes.get_area(graph, x_range=[a, b], color=YELLOW, opacity=0.5)
        self.play(FadeOut(rects), FadeIn(exact_area))
        self.wait(1)


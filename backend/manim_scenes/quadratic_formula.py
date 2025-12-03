"""
Manim Scene: Quadratic Formula
Visualizes the quadratic formula and finding roots
"""

from manim import *
import numpy as np


class QuadraticFormula(Scene):
    def construct(self):
        # Configuration: ax² + bx + c = 0
        a, b, c = 1, -5, 6
        
        # Title
        title = MathTex(r"ax^2 + bx + c = 0").scale(1.0).to_edge(UP, buff=0.4)
        self.play(FadeIn(title))
        self.wait(0.3)
        
        # Show the quadratic formula
        formula = MathTex(
            r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}"
        ).scale(0.9).next_to(title, DOWN, buff=0.5)
        self.play(Write(formula))
        self.wait(0.5)
        
        # Calculate discriminant
        discriminant = b**2 - 4*a*c
        disc_text = MathTex(
            r"\Delta = b^2 - 4ac = " + f"{discriminant}"
        ).scale(0.8).next_to(formula, DOWN, buff=0.3)
        self.play(Write(disc_text))
        self.wait(0.5)
        
        # Calculate roots
        root1 = (-b + np.sqrt(discriminant)) / (2*a)
        root2 = (-b - np.sqrt(discriminant)) / (2*a)
        
        roots_text = MathTex(
            f"x_1 = {root1:.1f}, \\quad x_2 = {root2:.1f}"
        ).scale(0.8).next_to(disc_text, DOWN, buff=0.3)
        self.play(Write(roots_text))
        self.wait(0.5)
        
        # Create axes and plot the quadratic
        axes = Axes(
            x_range=[-1, 6, 1],
            y_range=[-2, 8, 1],
            x_length=10,
            y_length=6,
            axis_config={"include_numbers": True, "font_size": 20},
            tips=False,
        ).shift(DOWN * 0.5)
        
        x_label = MathTex("x").next_to(axes.x_axis.get_end(), DOWN, buff=0.2)
        y_label = MathTex("f(x)").next_to(axes.y_axis.get_end(), LEFT, buff=0.2)
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.wait(0.2)
        
        # Plot quadratic function
        def quad_func(x):
            return a * x**2 + b * x + c
        
        graph = axes.plot(quad_func, x_range=[-0.5, 5.5], color=BLUE, stroke_width=3)
        graph_label = MathTex(f"f(x) = {a}x^2 + {b}x + {c}").set_color(BLUE).scale(0.7)
        graph_label.next_to(axes.c2p(4, quad_func(4)), UP, buff=0.2)
        
        self.play(Create(graph), FadeIn(graph_label, shift=0.1*UP))
        self.wait(0.3)
        
        # Mark roots on graph
        root1_point = axes.c2p(root1, 0)
        root2_point = axes.c2p(root2, 0)
        
        dot1 = Dot(root1_point, color=RED, radius=0.1)
        dot2 = Dot(root2_point, color=RED, radius=0.1)
        
        root1_label = MathTex(f"x_1 = {root1:.1f}").scale(0.6).next_to(root1_point, DOWN, buff=0.3)
        root2_label = MathTex(f"x_2 = {root2:.1f}").scale(0.6).next_to(root2_point, DOWN, buff=0.3)
        
        self.play(
            FadeIn(dot1), Write(root1_label),
            FadeIn(dot2), Write(root2_label)
        )
        self.wait(2)


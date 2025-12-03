"""
Manim Scene: Derivative of x²
Visualizes the derivative of f(x) = x²
"""

from manim import *
import numpy as np


class DerivativeXSquared(Scene):
    def construct(self):
        # Configuration
        x_range = [-3, 3, 1]
        y_range = [-1, 9, 1]
        
        # Title
        title = MathTex(r"\text{Derivative of } f(x) = x^2").scale(0.9).to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=0.2*DOWN))
        self.wait(0.5)
        
        # Create axes
        axes = Axes(
            x_range=x_range,
            y_range=y_range,
            x_length=10,
            y_length=6,
            axis_config={"include_numbers": True, "font_size": 24},
            tips=False,
        ).shift(DOWN * 0.2)
        
        x_label = MathTex("x").next_to(axes.x_axis.get_end(), DOWN, buff=0.2)
        y_label = MathTex("f(x)").next_to(axes.y_axis.get_end(), LEFT, buff=0.2)
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.wait(0.3)
        
        # Plot f(x) = x²
        def f(x):
            return x ** 2
        
        graph = axes.plot(f, x_range=[-3, 3], color=BLUE, stroke_width=3)
        graph_label = MathTex("f(x) = x^2").set_color(BLUE).scale(0.8)
        graph_label.next_to(axes.c2p(2.5, f(2.5)), UP, buff=0.2)
        
        self.play(Create(graph), FadeIn(graph_label, shift=0.1*UP))
        self.wait(0.5)
        
        # Show derivative formula
        derivative_formula = MathTex(r"f'(x) = 2x").scale(0.9)
        derivative_formula.to_edge(DOWN, buff=0.4)
        self.play(Write(derivative_formula))
        self.wait(0.5)
        
        # Animate tangent lines at different points
        x_values = [-2, -1, 0, 1, 2]
        colors = [RED, ORANGE, YELLOW, GREEN, PURPLE]
        
        for x_val, color in zip(x_values, colors):
            # Calculate derivative (slope) at this point
            slope = 2 * x_val
            y_val = f(x_val)
            point = axes.c2p(x_val, y_val)
            
            # Create tangent line
            tangent_length = 1.5
            tangent = Line(
                axes.c2p(x_val - tangent_length, y_val - slope * tangent_length),
                axes.c2p(x_val + tangent_length, y_val + slope * tangent_length),
                color=color,
                stroke_width=2.5
            )
            
            # Dot at the point
            dot = Dot(point, color=color, radius=0.08)
            
            # Label showing the slope
            slope_label = MathTex(
                f"f'({x_val}) = {slope}",
                font_size=28
            ).set_color(color)
            slope_label.next_to(point, UP + RIGHT, buff=0.3)
            
            self.play(
                Create(tangent),
                FadeIn(dot),
                Write(slope_label)
            )
            self.wait(0.4)
            self.play(FadeOut(slope_label))
        
        # Show derivative graph
        self.play(FadeOut(*[m for m in self.mobjects if isinstance(m, Line) and m != graph]))
        self.play(FadeOut(*[m for m in self.mobjects if isinstance(m, Dot)]))
        
        # Plot f'(x) = 2x
        def f_prime(x):
            return 2 * x
        
        derivative_graph = axes.plot(f_prime, x_range=[-3, 3], color=RED, stroke_width=3)
        derivative_label = MathTex("f'(x) = 2x").set_color(RED).scale(0.8)
        derivative_label.next_to(axes.c2p(2, f_prime(2)), UP, buff=0.2)
        
        self.play(Create(derivative_graph), FadeIn(derivative_label, shift=0.1*UP))
        self.wait(1)
        
        # Final summary
        summary = MathTex(
            r"\text{The derivative } f'(x) = 2x \text{ gives the slope at any point}"
        ).scale(0.7).to_edge(DOWN, buff=0.4)
        
        self.play(Transform(derivative_formula, summary))
        self.wait(2)


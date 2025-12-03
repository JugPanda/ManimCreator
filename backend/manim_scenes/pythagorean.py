"""
Manim Scene: Pythagorean Theorem
Visual proof of a² + b² = c²
"""

from manim import *


class PythagoreanTheorem(Scene):
    def construct(self):
        # Title
        title = MathTex(r"a^2 + b^2 = c^2").scale(1.2).to_edge(UP, buff=0.5)
        subtitle = Tex("Pythagorean Theorem").scale(0.8).next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(title), FadeIn(subtitle))
        self.wait(0.5)
        
        # Create a right triangle
        a, b = 3, 4  # Triangle sides
        c = np.sqrt(a**2 + b**2)  # Hypotenuse
        
        # Scale for visibility
        scale = 0.8
        a_scaled = a * scale
        b_scaled = b * scale
        c_scaled = c * scale
        
        # Triangle vertices
        A = np.array([-2, -1, 0])
        B = A + np.array([a_scaled, 0, 0])
        C = A + np.array([0, b_scaled, 0])
        
        # Create triangle
        triangle = Polygon(A, B, C, color=WHITE, stroke_width=2)
        self.play(Create(triangle))
        
        # Label sides
        a_label = MathTex("a").next_to((A + B) / 2, DOWN, buff=0.2)
        b_label = MathTex("b").next_to((A + C) / 2, LEFT, buff=0.2)
        c_label = MathTex("c").next_to((B + C) / 2, UP + RIGHT, buff=0.2)
        
        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(0.5)
        
        # Show squares on each side
        # Square on side a
        square_a = Square(side_length=a_scaled, color=BLUE, fill_opacity=0.5)
        square_a.move_to((A + B) / 2 + DOWN * a_scaled / 2)
        a_sq_label = MathTex("a^2", color=BLUE).move_to(square_a.get_center())
        
        # Square on side b
        square_b = Square(side_length=b_scaled, color=GREEN, fill_opacity=0.5)
        square_b.move_to((A + C) / 2 + LEFT * b_scaled / 2)
        b_sq_label = MathTex("b^2", color=GREEN).move_to(square_b.get_center())
        
        # Square on side c
        # Calculate position for square on hypotenuse
        angle = np.arctan(b / a)
        square_c = Square(side_length=c_scaled, color=RED, fill_opacity=0.5)
        square_c.move_to((B + C) / 2 + np.array([np.cos(angle + PI/2), np.sin(angle + PI/2), 0]) * c_scaled / 2)
        c_sq_label = MathTex("c^2", color=RED).move_to(square_c.get_center())
        
        self.play(
            FadeIn(square_a), Write(a_sq_label),
            FadeIn(square_b), Write(b_sq_label),
            FadeIn(square_c), Write(c_sq_label)
        )
        self.wait(1)
        
        # Show the equation
        equation = MathTex(r"a^2 + b^2 = c^2").scale(1.0).to_edge(DOWN, buff=0.5)
        self.play(Write(equation))
        self.wait(2)


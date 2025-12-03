"""
Manim Scene: Sine Wave Animation
Visualizes the sine function and its properties
"""

from manim import *
import numpy as np


class SineWave(Scene):
    def construct(self):
        # Configuration
        amplitude = 2
        frequency = 1
        phase = 0
        
        # Title
        title = MathTex(r"f(x) = A \sin(\omega x + \phi)").scale(0.9).to_edge(UP, buff=0.3)
        self.play(FadeIn(title, shift=0.2*DOWN))
        self.wait(0.3)
        
        # Create axes
        axes = Axes(
            x_range=[0, 4*PI, PI/2],
            y_range=[-3, 3, 1],
            x_length=12,
            y_length=6,
            axis_config={
                "include_numbers": True,
                "font_size": 20,
            },
            tips=False,
        ).shift(DOWN * 0.2)
        
        # Custom x labels for pi
        x_labels = VGroup()
        for i in range(5):
            x_val = i * PI
            if i == 0:
                label = MathTex("0")
            elif i == 1:
                label = MathTex(r"\pi")
            else:
                label = MathTex(f"{i}\\pi")
            label.scale(0.6)
            label.next_to(axes.c2p(x_val, 0), DOWN, buff=0.15)
            x_labels.add(label)
        
        y_label = MathTex("f(x)").next_to(axes.y_axis.get_end(), LEFT, buff=0.2)
        
        self.play(Create(axes), Write(x_labels), Write(y_label))
        self.wait(0.2)
        
        # Plot sine function
        def sine_func(x):
            return amplitude * np.sin(frequency * x + phase)
        
        graph = axes.plot(sine_func, x_range=[0, 4*PI], color=BLUE, stroke_width=3)
        graph_label = MathTex(
            f"f(x) = {amplitude}\\sin({frequency}x + {phase})"
        ).set_color(BLUE).scale(0.7)
        graph_label.next_to(axes.c2p(3*PI, amplitude), UP, buff=0.2)
        
        self.play(Create(graph), FadeIn(graph_label, shift=0.1*UP))
        self.wait(0.5)
        
        # Animate a point moving along the curve
        t = ValueTracker(0)
        dot = always_redraw(
            lambda: Dot(
                axes.c2p(t.get_value(), sine_func(t.get_value())),
                color=RED,
                radius=0.08
            )
        )
        
        vertical_line = always_redraw(
            lambda: DashedLine(
                axes.c2p(t.get_value(), 0),
                axes.c2p(t.get_value(), sine_func(t.get_value())),
                dash_length=0.05,
                color=RED
            )
        )
        
        self.play(FadeIn(dot), Create(vertical_line))
        self.play(t.animate.set_value(4*PI), run_time=4, rate_func=linear)
        self.wait(0.5)
        
        # Show properties
        properties = VGroup(
            MathTex(f"A = {amplitude} \\text{ (Amplitude)}"),
            MathTex(f"\\omega = {frequency} \\text{ (Frequency)}"),
            MathTex(f"\\phi = {phase} \\text{ (Phase)}")
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.7)
        properties.to_edge(DOWN, buff=0.4)
        
        self.play(Write(properties))
        self.wait(2)


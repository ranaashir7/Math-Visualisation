from manim import *
import numpy as np
import subprocess

class Rotating3DAxis(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=75 * DEGREES, theta=45 * DEGREES)
        axes = ThreeDAxes(
            x_range=[0, 4],  
            y_range=[-18, 18],  
            z_range=[-18, 18],  
        )
        
        self.add(axes)
        
        graph = axes.plot(lambda x: x**2, x_range=[0, 4], color=YELLOW)  
        
        self.play(Create(graph, run_time=3))
        
        surface = Surface(
            lambda u, v: axes.c2p(u, u**2 * np.cos(v), u**2 * np.sin(v)), 
            u_range=[0.01, 4], v_range=[0, TAU],
            resolution=(20, 40),
            fill_opacity=0.5, color=BLUE
        )
        
        self.play(Create(surface, run_time=3))
        
        self.play(Rotate(VGroup(axes, graph, surface), angle=2 * PI, axis=OUT, run_time=7, rate_func=smooth))
        
        self.wait()
        
        p = 2
        sliced_surface = Surface(
            lambda u, v: axes.c2p(u, u**2 * np.cos(v), u**2 * np.sin(v)), 
            u_range=[p, p + 0.05], v_range=[0, TAU],
            resolution=(20, 40),
            fill_opacity=0.5, color=BLUE
        )
        
        self.play(Transform(surface, sliced_surface))
        
        radius_line = Line(
            start=axes.c2p(p, 0, 0),
            end=axes.c2p(p, p**2 * np.cos(0), p**2 * np.sin(0)),
            color=RED
        )
        
        self.play(Create(radius_line, run_time=2))
        
        radius_label = MathTex("r = f(x)", color=RED).next_to(radius_line, RIGHT, buff=0.1)
        
        self.move_camera(phi=0, theta=-90 * DEGREES)
        self.play(Uncreate(surface, run_time=1))
        self.play(Write(radius_label, run_time=1))
        
        self.wait()
        self.clear()
        
        integral_label = MathTex(r"V = \int_{0}^{4} \pi r^2 dx")
        
        self.play(Write(integral_label))
        self.wait(2)

def main():
    command = [
        "manim",
        "-pql",
        "practicefile.py",  
    ]
    
    subprocess.run(command)

if __name__ == "__main__":
    main()

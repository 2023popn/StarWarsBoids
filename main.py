"""Ursina world and display.  Run: python main.py"""
from ursina import Ursina, Entity, EditorCamera, color, time

from boids import ships, step

app = Ursina()
models = [Entity(model='cube', scale=s.kind.size, color=getattr(color, s.kind.tint)) for s in ships]


def update():
    step(min(time.dt, 0.05))   # cap dt so a lag spike doesn't fling ships
    for s, m in zip(ships, models):
        m.position = s.pos
        m.look_at(m.position + s.vel)


camera = EditorCamera()   # right-drag to orbit, scroll to zoom
camera.z = 0
app.run()
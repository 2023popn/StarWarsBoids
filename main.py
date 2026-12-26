import random

from ursina import (Ursina, Entity, EditorCamera, Mesh, Vec3,
                    camera, color, window, time, Cone)

from world import World

app = Ursina()
window.color = color.black
world = World()

# ship affiliation colors
color_chart = {"rebel": color.azure, "empire": color.red}

# ships
models = []
for s in world.ships:
    w, h, length = s.kind.size
    ship = Entity()                      # this one gets look_at
    Entity(parent=ship, model=Cone(resolution=8),
           color=color_chart[s.affiliation],
           rotation_x=90,                # tip: +y -> +z
           scale=(w, length, h),         # y is the cone's length
           z=-length / 2)                # center it on the ship
    models.append(ship)
print(len(models))

# stars
pts = [Vec3(random.gauss(0, 1), random.gauss(0, 1),
            random.gauss(0, 1)).normalized() * 500
       for _ in range(2000)]
stars = Entity(model=Mesh(vertices=pts, mode='point', thickness=2),
               unlit=True)
stars.setBin('background', 0)
stars.setDepthWrite(False)

# camera
editor_cam = EditorCamera()
editor_cam.target_z = -60          # starting distance


def update():                      # Ursina calls this every frame
    world.step(min(time.dt, 0.05))

    for s, m in zip(world.ships, models):
        m.position = s.pos
        m.look_at(m.position + s.vel)

    # zoom limits
    editor_cam.target_z = max(-150, min(editor_cam.target_z, -5))
    stars.world_position = camera.world_position


app.run()
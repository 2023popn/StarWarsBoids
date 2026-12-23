from boids import Ship, ShipType, step

class World:
    def __init__(self, count=60, bound=25):
        self.bound = bound
        fighter = ShipType(tint='azure')
        self.ships = [Ship(fighter) for _ in range(count)]

    def step(self, dt):
        step(self.ships, self.bound, dt)
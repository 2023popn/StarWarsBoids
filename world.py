from boids import Ship, step
from ships import *

class World:
    def __init__(self, count=10, bound=25):
        self.bound = bound
        #fighter = ShipType(tint='azure')
        self.ships = ([Ship(tie) for _ in range(count)] +
                      [Ship(xwing) for _ in range(count)])


    def step(self, dt):
        step(self.ships, self.bound, dt)
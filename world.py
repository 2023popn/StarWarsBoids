from ursina.color import tint

from boids import Ship, step
from ships import *

class World:
    def __init__(self, count=30, bound=25):
        self.bound = bound
        #fighter = ShipType(tint='azure')

        rebel_ships = [Ship(xwing, "rebel") for _ in range(count)]
        empire_ships = [Ship(tie, "empire") for _ in range(count)]

        self.ships = (rebel_ships + empire_ships)


    def step(self, dt):
        step(self.ships, self.bound, dt)
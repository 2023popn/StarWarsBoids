"""Boid logic. No display code here."""
import math
import random
from dataclasses import dataclass

from panda3d.core import Vec3


@dataclass
class ShipType:
    vmin: float = 4
    vmax: float = 10
    amax: float = 6          # throttle limit
    wmax: float = 2          # turn rate limit, rad/s
    view: float = 8          # neighbor radius
    personal: float = 2.5    # separation radius
    ks: float = 12
    ka: float = 1.5
    kc: float = 0.5
    size: tuple = (0.4, 0.2, 1.0)
    tint: str = 'white'      # ursina color name


def rand_vec(r):
    return Vec3(random.uniform(-r, r), random.uniform(-r, r), random.uniform(-r, r))


class Ship:
    def __init__(self, kind):
        self.kind = kind
        self.pos = rand_vec(15)
        self.vel = rand_vec(1).normalized() * kind.vmin
        self.acc = Vec3(0, 0, 0)

    def steering(self, ships):
        """Read only: must not change any ship."""
        k = self.kind
        sep, vel_sum, pos_sum, n = Vec3(0, 0, 0), Vec3(0, 0, 0), Vec3(0, 0, 0), 0
        for other in ships:
            if other is self:
                continue
            offset = self.pos - other.pos
            d = offset.length()
            if d > k.view:
                continue
            if 0 < d < k.personal:
                sep += offset / (d * d)
            vel_sum += other.vel
            pos_sum += other.pos
            n += 1

        acc = sep * k.ks
        if n:
            acc += (vel_sum / n - self.vel) * k.ka
            acc += (pos_sum / n - self.pos) * k.kc

        # soft boundary: pull back toward the origin if too far out
        dist = self.pos.length()
        if dist > BOUND:
            acc -= self.pos / dist * (dist - BOUND)

        # TODO: your ship logic here (chase, evade, formation, ...)
        return acc

    def integrate(self, dt):
        k = self.kind
        speed = self.vel.length()
        fwd = self.vel / speed

        along = self.acc.dot(fwd)
        side = self.acc - fwd * along
        side_mag = side.length()

        throttle = max(-k.amax, min(along, k.amax))
        speed = max(k.vmin, min(speed + throttle * dt, k.vmax))

        if side_mag > 1e-6:
            phi = min(side_mag / speed, k.wmax) * dt
            fwd = fwd * math.cos(phi) + side / side_mag * math.sin(phi)
            fwd = fwd.normalized()

        self.vel = fwd * speed
        self.pos += self.vel * dt


BOUND = 25
FIGHTER = ShipType(tint='azure')
ships = [Ship(FIGHTER) for _ in range(60)]


def step(dt):
    for s in ships:
        s.acc = s.steering(ships)
    for s in ships:
        s.integrate(dt)
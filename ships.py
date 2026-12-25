from dataclasses import dataclass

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
    cost: int = 1
    affiliation: str = ''

tie = ShipType(
    vmin=2,
    vmax=15,
    amax=10,
    wmax=5,
    tint='red',
    affiliation='empire'
)

xwing = ShipType(
    vmin=3,
    vmax=10,
    amax=8,
    wmax=3,
    tint='blue',
    cost=2,
    affiliation='rebels'
)
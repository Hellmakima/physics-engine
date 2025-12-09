from dataclasses import dataclass
from pygame import Vector2

@dataclass
class Circle:
    pos: Vector2
    radius: float
    velocity: Vector2
    mass: float

    def simulate(self):
        self.pos += self.velocity
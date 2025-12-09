from dataclasses import dataclass
from pygame import Vector2

@dataclass
class Circle:
    pos: Vector2
    radius: float
    velocity: Vector2
    mass: float

    def simulate(self):
        if self.pos.y + self.radius > 600 or self.pos.y - self.radius < 0:
            self.velocity.y *= -1
        if self.pos.x + self.radius > 800 or self.pos.x - self.radius < 0:
            self.velocity.x *= -1
        self.pos += self.velocity
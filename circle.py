from dataclasses import dataclass
import pygame as p
from item import Item
from line import Line
@dataclass
class Circle(Item):
    pos: p.Vector2
    radius: float
    velocity: p.Vector2
    mass: float = 0

    def __post_init__(self):
        if self.mass == 0:
            self.mass = self.radius**2

    def simulate(self):
        if self.pos.y + self.radius > 600 or self.pos.y - self.radius < 0:
            self.velocity.y *= -1
        if self.pos.x + self.radius > 800 or self.pos.x - self.radius < 0:
            self.velocity.x *= -1
        self.pos += self.velocity

    def draw(self, screen):
        p.draw.circle(screen, (255, 255, 255), self.pos, self.radius)

    def get_hit_box(self):
        return p.Rect(self.pos.x - self.radius, self.pos.y - self.radius, self.radius*2, self.radius*2)

    def collide(self, other):
        if isinstance(other, Circle):
            if self.pos.distance_to(other.pos) < self.radius + other.radius:
                """
                Collision between two circles
                p = 2 * (v1 - v2) dot n / (m1 + m2)

                v1 = v1 - p * m2 * n
                v2 = v2 + p * m1 * n
                """
                n = (self.pos - other.pos).normalize() # normal vector
                p = 2 * (self.velocity - other.velocity).dot(n) / (self.mass + other.mass) # how much each velocity points along the normal vector
                self.velocity = self.velocity - p * other.mass * n
                other.velocity = other.velocity + p * self.mass * n
            return

        if isinstance(other, Line):
            pass

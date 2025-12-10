from dataclasses import dataclass
import pygame as p
from item import Item
@dataclass
class Circle(Item):
    pos: p.Vector2
    radius: float
    velocity: p.Vector2
    mass: float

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
        return True

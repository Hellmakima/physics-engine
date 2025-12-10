from dataclasses import dataclass
import pygame as p
from math import cos, sin, pi
from item import Item

@dataclass
class Line(Item):
    pos: p.Vector2
    angle: float
    velocity: p.Vector2
    angular_velocity: float
    length: float

    @classmethod
    def from_endpoints(
        cls,
        start:p.Vector2,
        end:p.Vector2,
        velocity:p.Vector2|None=None,
        angular_velocity=0,
        rigid=False
    ):
        if velocity is None:
            velocity = p.Vector2(0, 0)
        pos = (start + end) / 2
        diff = end - start
        length = diff.length()
        angle = diff.as_polar()[1] * pi / 180.0
        return cls(
            pos=pos,
            rigid=rigid,
            angle=angle,
            velocity=velocity,
            angular_velocity=angular_velocity,
            length=length
        )


    def __post_init__(self):
        pass

    def draw(self, screen:p.Surface):
        dx = cos(self.angle)
        dy = sin(self.angle)
        start = self.pos - p.Vector2(dx, dy) * self.length/2
        end = self.pos + p.Vector2(dx, dy) * self.length/2
        p.draw.line(screen, (255, 255, 255), start, end)

    def simulate(self):
        self.pos += self.velocity
        self.angle += self.angular_velocity

    def get_hit_box(self):
        dx = cos(self.angle)
        dy = sin(self.angle)
        start = self.pos - p.Vector2(dx, dy) * self.length/2
        end = self.pos + p.Vector2(dx, dy) * self.length/2
        return p.Rect(start.x, start.y, end.x - start.x, end.y - start.y)

    def collide(self, other):
        return True

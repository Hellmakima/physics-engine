from dataclasses import dataclass
import pygame as p
from math import cos, sin, pi
from item import Item

@dataclass
class Line(Item):
    """
    Generic Line
    can be a part of a shape.
    if collided then parent_item will be set to the item that collided with it
    """
    start: p.Vector2
    end: p.Vector2
    parent_item: Item | None = None

    def draw(self, screen:p.Surface):
        p.draw.line(screen, (255, 255, 255), self.start, self.end)

    def get_hit_box(self):
        return p.Rect(self.start.x, self.start.y, self.end.x - self.start.x + 1, self.end.y - self.start.y + 1)

    def collide(self, other: Item):
        from circle import Circle
        if self.parent_item is not None:
            self.parent_item.collide(other)
            return
        elif isinstance(other, Line):
            pass
        elif isinstance(other, Circle):
            print("collide with circle")
            pass
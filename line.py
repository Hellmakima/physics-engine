from dataclasses import dataclass
import pygame as p
# from math import cos, sin, pi
from item import Item
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from circle import Circle

@dataclass
class Line(Item):
    """
    Generic Line
    can be a part of a shape.
    if so and collided then parent_item will be set to the item that collided with it
    """
    start: p.Vector2
    end: p.Vector2
    parent_item: Item | None = None

    def draw(self, screen:p.Surface):
        p.draw.line(screen, (255, 255, 255), self.start, self.end)

    def get_hit_box(self):
        return p.Rect(self.start.x, self.start.y, self.end.x - self.start.x + 1, self.end.y - self.start.y + 1)

    def line_collide_circle(self, other: "Circle"):
        """
        Line and Circle Collision

        Handled in parts:
        if colliding with line ends or rest of the line
        """
        if self.rigid:
            # endpoint check
            for pt in (self.start, self.end):
                if pt.distance_to(other.pos) < other.radius:
                    n = (other.pos - pt).normalize()
                    v = other.velocity
                    other.velocity = v - 2 * v.dot(n) * n
                    other.pos += other.velocity
                    return

            # middle segment check
            d = (self.end - self.start).normalize()
            n = p.Vector2(d.y, -d.x)

            # projection test: circle center projected onto line lies inside segment
            t = (other.pos - self.start).dot(d)
            if 0 < t < (self.end - self.start).length():
                # distance to line
                dist = abs((other.pos - self.start).dot(n))
                if dist < other.radius:
                    v = other.velocity
                    other.velocity = v - 2 * v.dot(n) * n
                    other.pos += other.velocity

        else:
            pass


    def collide(self, other: Item):
        from circle import Circle
        if self.parent_item is not None:
            self.parent_item.collide(other)
            return
        elif isinstance(other, Line):
            pass
        elif isinstance(other, Circle):
            self.line_collide_circle(other)


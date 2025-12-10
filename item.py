from abc import ABC, abstractmethod
import pygame as p
from dataclasses import dataclass


@dataclass
class Item(ABC):
    pos: p.Vector2
    rigid: bool # if true, collision will not affect velocity

    @abstractmethod
    def simulate(self):
        pass

    @abstractmethod
    def draw(self, screen:p.Surface):
        pass

    @abstractmethod
    def get_hit_box(self) -> p.Rect:
        pass

    @abstractmethod
    def collide(self, other):
        pass
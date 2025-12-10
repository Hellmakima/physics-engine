from abc import ABC, abstractmethod
import pygame as p

class Item(ABC):
    rigid:bool = True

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
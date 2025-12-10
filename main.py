import pygame as p
from circle import Circle
from line import Line
from item import Item
from typing import List
FPS = 60

def main():
    p.init()
    screen = p.display.set_mode((800, 600))
    p.display.set_caption("Physics Engine")
    clock = p.time.Clock()
    circle = Circle(p.Vector2(400, 300), False, 40, p.Vector2(2, -2), 1)
    line = Line(
        p.Vector2(400, 300),True,0, p.Vector2(0, 0), 0, 800
    )
    items:List[Item] = [
        circle, line,
        Circle(p.Vector2(300, 300), False, 40, p.Vector2(2, -2), 1)
    ]

    while True:
        clock.tick(FPS)
        for event in p.event.get():
            if event.type == p.QUIT or event.type == p.KEYDOWN:
                p.quit()
                quit()

        screen.fill((0, 0, 0))
        for item in items:
            for item2 in items:
                if item == item2:
                    continue
                if item.get_hit_box().colliderect(item2.get_hit_box()):
                    item.collide(item2)
            item.simulate()
            item.draw(screen)
        p.display.flip()


if __name__ == "__main__":
    main()

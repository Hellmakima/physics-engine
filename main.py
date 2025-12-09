import pygame as p
from circle import Circle

FPS = 60

def main():
    p.init()
    screen = p.display.set_mode((800, 600))
    p.display.set_caption("Physics Engine")
    clock = p.time.Clock()
    circle = Circle(p.Vector2(400, 300), 100, p.Vector2(2, -2), 1)

    while True:
        clock.tick(FPS)
        for event in p.event.get():
            if event.type == p.QUIT or event.type == p.KEYDOWN:
                p.quit()
                quit()

        screen.fill((0, 0, 0))
        circle.simulate()
        p.draw.circle(screen, (255, 255, 255), circle.pos, circle.radius)
        p.display.flip()


if __name__ == "__main__":
    main()

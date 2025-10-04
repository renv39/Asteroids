import pygame
import sys
from constants import *
from player import *
from asteroidfield import *


def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updateables = pygame.sprite.Group()
    drawables = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updateables, drawables)
    Player.containers = (updateables, drawables)
    AsteroidField.containers = updateables
    Shot.containers = (shots, updateables, drawables)

    asteroid_field = AsteroidField()
    p = Player(x, y)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updateables.update(dt)

        for asteroid in asteroids:
            if p.isColliding(asteroid):
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if shot.isColliding(asteroid):
                    shot.kill()
                    asteroid.split()
            
        screen.fill("#000000")
        for drawable in drawables:
            drawable.draw(screen)
        pygame.display.flip()

        # limit the framerate to 60fps
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()

import pygame
import sys

from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

from constants import *


def main():
    pygame.init()

    # Define clock
    clock = pygame.time.Clock()
    dt = 0

    # Define screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Define groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    # Define objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Empty screen
        screen.fill((0, 0, 0))

        # Update object positions
        updatable.update(dt)

        # Check for collisions
        for asteroid in asteroids:
            if asteroid.collision(player):
                sys.exit("Game over!")

            for shot in shots:
                if shot.collision(asteroid):
                    asteroid.split()
                    shot.kill()

        # Draw objects
        for drawing in drawable:
            drawing.draw(screen)

        # Populate screen
        pygame.display.flip()

        # Delta time update
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()

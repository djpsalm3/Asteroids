import pygame
import constants
from constants import *
import player
import asteroidfield
from asteroid import Asteroid
import sys
import shot

def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()

    dt = 0

    shots = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroidfield.AsteroidField.containers = (updatable,)
    Asteroid.containers = (updatable, drawable, asteroids)
    player.Player.containers = (updatable, drawable)
    shot.Shot.containers = (updatable, drawable, shots)
    asteroidfield.AsteroidField()
    my_player = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))
        for thing in drawable:
            thing.draw(screen)
        updatable.update(dt)

        for asteroid in asteroids:
            if my_player.collision(asteroid):
                print("Game over!")
                sys.exit()
        for asteroid in asteroids:
            for fired_shot in shots:
                if fired_shot.collision(asteroid):
                    asteroid.split()
                    fired_shot.kill()
        pygame.display.flip()
        clock.tick(60)

        dt = clock.tick(60) / 1000

        




if __name__ == "__main__":
    main()

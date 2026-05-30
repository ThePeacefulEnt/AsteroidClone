import pygame
import sys
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, player_radius
from circleshape import *
def main():
    print(f"Starting Asteroids with pygame version: VERSION")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Clock = pygame.time.Clock()
    dt = 0.0
    #Groups
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    #Containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    #Player creation
    player = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    active_field = AsteroidField()
    #Game Loop starts
    while True:
        log_state()

        for event in pygame.event.get():
             if event.type == pygame.QUIT:
                 pygame.quit()
                 return

        dt = Clock.tick(60) / 1000

        screen.fill("black", rect=None, special_flags=0)
        #Update all sprites
        updatable.update(dt)

        #check for collisions
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                raise sys.exit(["Game over!"])
            else:
                pass

        #redraw each frame
        for item in drawable:
            item.draw(screen)

        pygame.display.flip()


if __name__ == "__main__":
    main()

print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")

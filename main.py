import pygame
import sys
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, player_radius
from circleshape import *
from shot import Shot


    #game initalizes and screen is built, clock and time are added
def main():
    print(f"Starting Asteroids with pygame version: VERSION")
    pygame.init()
    pygame.font.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Clock = pygame.time.Clock()
    dt = 0.0
    player_lives = 3

    #score setup
    score = 0
    game_font = pygame.font.Font(None, 36)

    #Groups
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #Containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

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
                if player_lives > 0:
                    player_lives -= 1
                    player.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
                    player.velocity.xy = (0, 0)
                    return
                else:
                    log_event("player_hit")
                    sys.exit(["Game over!"])
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    if asteroid.radius > 40:
                        score += 20
                    elif asteroid.radius > 20:
                        score += 50
                    else:
                        score += 100
                    break
            else:
                pass

        #redraw each frame
        for item in drawable:
            item.draw(screen)
        #draw in the score
        score_surface = game_font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_surface, (20, 20))
        pygame.display.flip()


if __name__ == "__main__":
    main()

print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")


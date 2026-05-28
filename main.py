import pygame
from logger import log_state


from constants import SCREEN_WIDTH, SCREEN_HEIGHT

def main():
    print(f"Starting Asteroids with pygame version: VERSION")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Clock = pygame.time.Clock()
    dt = 0.0


    while True:
        log_state()
        for event in pygame.event.get():
             if event.type == pygame.QUIT:
                 pygame.quit()
                 return
        screen.fill("black", rect=None, special_flags=0)
        pygame.display.flip()
        Clock.tick(60)
        dt = Clock.tick(60) / 1000
        


if __name__ == "__main__":
    main()

print(f"Screen width: {SCREEN_WIDTH}")
print(f"Screen height: {SCREEN_HEIGHT}")

import pygame
from circleshape import CircleShape
from constants import *

class Player(CircleShape):
    
    def __init__(self, x, y):
        super().__init__(x, y, player_radius)
        self.rotation = 0
        self.x = x
        self.y = y
        
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, "white", self.triangle(), line_width)

    def rotate(self, dt):
        self.dt = dt
        self.rotation += player_turn_speed * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        #rotate left
        if keys[pygame.K_a]:
            self.rotate(-dt)
        #rotate right
        if keys[pygame.K_d]:
            self.rotate(dt)
        #move forward
        if keys[pygame.K_w]:
            self.move(dt)
        #move backward
        if keys[pygame.K_s]:
            self.move(-dt)

    def move(self, dt):
        self.dt = dt
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * player_speed * dt
        self.position += rotated_with_speed_vector

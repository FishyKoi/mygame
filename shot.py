import pygame
from circleshape import CircleShape

class Shot(CircleShape):
    def __init__(self, x, y, *groups):
        super().__init__(x, y, 5, *groups)  # radius = 5
        self.velocity = pygame.Vector2(0, -400)

    def draw(self, screen):
        pygame.draw.circle(screen, "red", (int(self.position.x), int(self.position.y)), self.radius)

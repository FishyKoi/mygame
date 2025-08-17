import pygame

class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius, *groups):
        super().__init__()

        # Add to any containers if defined
        if hasattr(self, "containers"):
            self.add(*self.containers)

        # Also add to groups passed to constructor
        if groups:
            self.add(*groups)

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        pass

    def update(self, dt):
        # Move sprite according to its velocity
        self.position += self.velocity * dt

    def collides_with(self, other):
        return self.position.distance_to(other.position) <= (self.radius + other.radius)

from circleshape import CircleShape
import pygame
from logger import log_event
from constants import LINE_WIDTH
import random
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)
    

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return

        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        child_radius = self.radius - ASTEROID_MIN_RADIUS

        a1 = Asteroid(self.position.x, self.position.y, child_radius)
        a1.velocity = self.velocity.rotate(angle)

        a2 = Asteroid(self.position.x, self.position.y, child_radius)
        a2.velocity = self.velocity.rotate(-angle)

        self.kill()

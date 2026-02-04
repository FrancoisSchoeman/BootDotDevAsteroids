import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, 'white', self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event('asteroid_split')
        random_angle = random.uniform(20, 50)
        split1 = self.velocity.rotate(random_angle)
        split2 = self.velocity.rotate(-random_angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        x, y = self.position
        
        ast1 = Asteroid(x, y, new_radius)
        ast1.velocity = split1 * 1.2
        ast2 = Asteroid(x, y, new_radius)
        ast2.velocity = split2 * 1.2
        
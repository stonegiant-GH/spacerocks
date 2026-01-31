from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
import pygame
import random
from logger import log_event

class Asteroid(CircleShape):

    def __init__ (self, x, y, radius):
        super().__init__(x, y, radius)


    def split(self):
        log_event("asteroid_split")
        splinter_radius = self.radius - ASTEROID_MIN_RADIUS
        splinter_1 = Asteroid(self.position.x, self.position.y, splinter_radius)
        splinter_2 = Asteroid(self.position.x, self.position.y, splinter_radius)
        splinter_angle = random.uniform(20, 50)
        splinter_1.velocity.rotate(splinter_angle)
        splinter_1.velocity *= 1.2
        splinter_2.velocity.rotate(-splinter_angle)
        splinter_2.velocity *= 1.2


    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt


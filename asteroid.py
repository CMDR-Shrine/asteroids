import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random



class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand_angle = random.uniform(20,50)
        vec_a = self.velocity.rotate(rand_angle)
        vec_b = self.velocity.rotate(-rand_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        small_ast_a = Asteroid(self.position.x, self.position.y, new_radius)
        small_ast_b = Asteroid(self.position.x, self.position.y, new_radius)

        small_ast_a.velocity = vec_a * 1.2
        small_ast_b.velocity = vec_b











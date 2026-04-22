import pygame
from circleshape import CircleShape 
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
import random


class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
        self.x = x
        self.y = y
        self.position=pygame.Vector2(self.x,self.y)

    def draw(self, screen):
        pygame.draw.circle(
        screen,
        "white", 
        self.position, 
        self.radius,
        LINE_WIDTH
        )
        
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            self.radius -= ASTEROID_MIN_RADIUS
            velocity1 = self.velocity.rotate(angle)
            velocity2 = self.velocity.rotate(-angle)
            asteroid1 = Asteroid(self.position.x, self.position.y, self.radius)
            asteroid2 = Asteroid(self.position.x, self.position.y, self.radius)

            asteroid1.velocity = velocity1 * 1.2
            asteroid2.velocity = velocity2 * 1.2

            asteroid1.add(*self.groups())
            asteroid2.add(*self.groups())
            self.kill()

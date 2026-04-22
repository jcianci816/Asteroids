from circleshape import CircleShape
from constants import SHOT_RADIUS
import pygame
from constants import LINE_WIDTH

class Shot(CircleShape):

    def __init__(self, x,y, SHOT_RADIUS):
        super().__init__(x,y, SHOT_RADIUS)
        self.x = x
        self.y = y
        self.position = pygame.Vector2(self.x,self.y)
        self.velocity = pygame.Vector2(0,0)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white", 
            self.position, 
            SHOT_RADIUS
        )
    
    def update(self, dt):
        self.position += self.velocity * dt


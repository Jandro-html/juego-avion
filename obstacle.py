import pygame
import random

class Obstacle:
    def __init__(self, screen_w, screen_h):
        self.screen_w = screen_w
        self.speed = random.randint(4, 8)

        self.image = pygame.image.load("assets/obstacle.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 60))

        self.rect = self.image.get_rect()
        self.rect.x = screen_w
        self.rect.y = random.randint(0, screen_h - self.rect.height)

    def update(self):
        self.rect.x -= self.speed

    def off_screen(self):
        return self.rect.right < 0

    def draw(self, screen):
        screen.blit(self.image, self.rect)
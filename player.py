import pygame

class Player:
    def __init__(self, screen_w, screen_h):
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.speed = 5

        # Cargar imagen
        self.image = pygame.image.load("assets/player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 50))  # ajusta el tamaño

        # El rect se usa para posición y colisiones
        self.rect = self.image.get_rect()
        self.rect.center = (100, screen_h // 2)

    def update(self, keys):
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed

        self.rect.clamp_ip(pygame.Rect(0, 0, self.screen_w, self.screen_h))

    def draw(self, screen):
        screen.blit(self.image, self.rect)  # blit dibuja la imagen en pantalla
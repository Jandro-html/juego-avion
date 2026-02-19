import pygame
import sys
from player import Player
from obstacle import Obstacle
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Juego de Jandro")

clock = pygame.time.Clock()
FPS = 60
font = pygame.font.SysFont(None, 36)

# Colores
WHITE = (255, 255, 255)
SKY = (135, 206, 235)
RED = (220, 50, 50)

def main():
    player = Player(WIDTH, HEIGHT)
    obstacles = []
    score = 0
    spawn_timer = 0
    spawn_interval = 90  # frames entre obstáculos
    running = True

    while running:
        clock.tick(FPS)
        spawn_timer += 1
        score += 1

        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Input
        keys = pygame.key.get_pressed()
        player.update(keys)

        # Spawn obstáculos
        if spawn_timer >= spawn_interval:
            obstacles.append(Obstacle(WIDTH, HEIGHT))
            spawn_timer = 0
            spawn_interval = max(30, spawn_interval - 1)  # aumenta dificultad

        # Actualizar obstáculos
        for obs in obstacles:
            obs.update()
        obstacles = [o for o in obstacles if not o.off_screen()]

        # Colisiones
        for obs in obstacles:
            if player.rect.colliderect(obs.rect):
                print(f"Game Over! Puntuación: {score // 60}")
                pygame.quit()
                sys.exit()

        # Dibujar
        screen.fill(SKY)
        player.draw(screen)
        for obs in obstacles:
            obs.draw(screen)

        score_text = font.render(f"Score: {score // 60}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.flip()

main()
# Carga el fondo una vez fuera del loop
background = pygame.image.load("assets/background.png").convert()
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Dentro del loop, en lugar de screen.fill(SKY):
screen.blit(background, (0, 0))
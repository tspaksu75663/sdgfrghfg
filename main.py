import sys
import pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("gm")
clock = pygame.time.Clock()
BG_COLOR = (112, 00, 153)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(BG_COLOR)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
sys.exit()
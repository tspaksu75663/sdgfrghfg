import sys
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 32)

state = "menu"

buttons = {
    "Играть": pygame.Rect(300, 180, 200, 50),
    "Настройки": pygame.Rect(300, 250, 200, 50),
    "Рекорды": pygame.Rect(300, 320, 200, 50),
    "Выход": pygame.Rect(300, 390, 200, 50),
}
btn_back = pygame.Rect(300, 450, 200, 50)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if state == "menu":
                for name, rect in buttons.items():
                    if rect.collidepoint(event.pos):
                        if name == "Выход":
                            pygame.quit()
                            sys.exit()
                        state = name
            elif btn_back.collidepoint(event.pos):
                state = "menu"

    screen.fill((112, 0, 153))

    if state == "menu":
        for name, rect in buttons.items():
            pygame.draw.rect(screen, (70, 0, 100), rect)
            text = font.render(name, True, (255, 255, 255))
            screen.blit(text, text.get_rect(center=rect.center))
    else:
        text = font.render(f"Раздел: {state}", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=(400, 250)))

        pygame.draw.rect(screen, (70, 0, 100), btn_back)
        back_text = font.render("Назад", True, (255, 255, 255))
        screen.blit(back_text, back_text.get_rect(center=btn_back.center))

    pygame.display.flip()
    clock.tick(60)

import sys
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 32)

state = "menu"
selected_level = 1

buttons = {
    "Играть": pygame.Rect(300, 180, 200, 50),
    "Настройки": pygame.Rect(300, 250, 200, 50),
    "Рекорды": pygame.Rect(300, 320, 200, 50),
    "Выход": pygame.Rect(300, 390, 200, 50),
}

levels = {}
for i in range(6):
    x = 140 + (i % 3) * 180
    y = 180 + (i // 3) * 80
    levels[i + 1] = pygame.Rect(x, y, 160, 60)

btn_back = pygame.Rect(300, 450, 200, 50)


def draw_btn(rect, text):
    pygame.draw.rect(screen, (70, 0, 100), rect)
    txt = font.render(text, True, (255, 255, 255))
    screen.blit(txt, txt.get_rect(center=rect.center))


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

            elif state == "Играть":
                for lvl, rect in levels.items():
                    if rect.collidepoint(event.pos):
                        selected_level = lvl
                        state = "level"
                if btn_back.collidepoint(event.pos):
                    state = "menu"

            elif btn_back.collidepoint(event.pos):
                state = "Играть" if state == "level" else "menu"

    screen.fill((112, 0, 153))

    if state == "menu":
        for name, rect in buttons.items():
            draw_btn(rect, name)

    elif state == "Играть":
        for lvl, rect in levels.items():
            draw_btn(rect, f"Уровень {lvl}")
        draw_btn(btn_back, "Назад")

    elif state == "level":
        text = font.render(f"Вы запустили Уровень {selected_level}!", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=(400, 250)))
        draw_btn(btn_back, "Назад")

    else:
        text = font.render(f"Раздел: {state}", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=(400, 250)))
        draw_btn(btn_back, "Назад")

    pygame.display.flip()
    clock.tick(60)

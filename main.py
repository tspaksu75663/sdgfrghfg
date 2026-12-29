import sys
import pygame

pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 32)
small_font = pygame.font.SysFont("arial", 20)

state = "menu"
selected_level = 1
sound_enabled = True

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

# Компактная кнопка звука в левом верхнем углу
btn_sound = pygame.Rect(15, 15, 130, 36)
btn_back = pygame.Rect(300, 450, 200, 50)


def toggle_sound():
    global sound_enabled
    sound_enabled = not sound_enabled
    volume = 1.0 if sound_enabled else 0.0
    pygame.mixer.music.set_volume(volume)
    for ch in range(pygame.mixer.get_num_channels()):
        pygame.mixer.Channel(ch).set_volume(volume)


def draw_btn(rect, text, btn_font=font, active=False):
    color = (140, 30, 180) if active else (70, 0, 100)
    pygame.draw.rect(screen, color, rect)
    txt = btn_font.render(text, True, (255, 255, 255))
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

            elif state == "level":
                if btn_sound.collidepoint(event.pos):
                    toggle_sound()
                elif btn_back.collidepoint(event.pos):
                    state = "Играть"

            elif btn_back.collidepoint(event.pos):
                state = "menu"

    screen.fill((112, 0, 153))

    if state == "menu":
        for name, rect in buttons.items():
            draw_btn(rect, name)

    elif state == "Играть":
        for lvl, rect in levels.items():
            draw_btn(rect, f"Уровень {lvl}")
        draw_btn(btn_back, "Назад")

    elif state == "level":
        sound_text = "Звук: ВКЛ" if sound_enabled else "Звук: ВЫКЛ"
        draw_btn(btn_sound, sound_text, btn_font=small_font, active=sound_enabled)

        text = font.render(f"Вы запустили Уровень {selected_level}!", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=(400, 250)))
        draw_btn(btn_back, "Назад")

    else:
        text = font.render(f"Раздел: {state}", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=(400, 250)))
        draw_btn(btn_back, "Назад")

    pygame.display.flip()
    clock.tick(60)

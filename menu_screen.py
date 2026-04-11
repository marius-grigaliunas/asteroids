import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH


def menu_screen(screen, clock):
    title_font = pygame.font.Font(None, 72)
    menu_font =  pygame.font.Font(None, 36)

    title = title_font.render("ASTEROIDS", True, "white")
    title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
    options = ["Play - ENTER", "Quit - ESC"]
    start_y = SCREEN_HEIGHT // 2
    line_height = 50
    
    screen.blit(title, title_rect)
    
    for i, label in enumerate(options):
        surf = menu_font.render(label, True, (200, 200, 200))
        rect = surf.get_rect(center=(SCREEN_WIDTH // 2, start_y + i * line_height))
        screen.blit(surf, rect)
    
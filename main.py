from math import log
import sys
import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from play_state import play_state
from player import Player
from shot import Shot

title_font = pygame.font.Font(None, 72)
menu_font =  pygame.font.Font(None, 36)

title = title_font.render("ASTEROIDS", True, "white")
title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
options = ["Play - ENTER", "Quit - ESC"]
start_y = SCREEN_HEIGHT // 2
line_height = 50

def menu_screen(screen, clock):
    
    while(True):
        screen.fill("black")

        screen.blit(title, title_rect)
        
        for i, label in enumerate(options):
            surf = menu_font.render(label, True, (200, 200, 200))
            rect = surf.get_rect(center=(SCREEN_WIDTH // 2, start_y + i * line_height))
            screen.blit(surf, rect)

        pygame.display.flip()

def main():

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()

    dtime = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()

    menu_screen(screen, clock)

    # play_state(screen, clock, player, asteroids, shots, updatable, drawable)


if __name__ == "__main__":
    main()

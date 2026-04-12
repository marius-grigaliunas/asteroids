from math import log
import sys
import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from menu_screen import menu_screen
from play_state import play_state
from player import Player
from shot import Shot

def main():

    menu_state = True
    game_state = False
    game_over = False

    quit_game = False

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

    while(not quit_game):
        screen.fill("black")
        keys = pygame.key.get_pressed()

        if keys[pygame.K_ESCAPE]:
            quit_game = True
            # return
        if keys[pygame.K_RETURN]:
            updatable.empty()
            drawable.empty()
            asteroids.empty()
            shots.empty()

            player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
            asteroid_field = AsteroidField()

            menu_state = False
            game_over = False
            game_state = True
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
    
        if menu_state:
            menu_screen(screen, clock)
        
        if game_state:
            game_over = play_state(screen, player, asteroids, shots, updatable, drawable, dtime)

        if game_over:
            menu_state = True
            game_state = False

        dtime = clock.tick(60) / 1000  # pyright: ignore[reportUndefinedVariable]
        pygame.display.flip()

if __name__ == "__main__":
    main()

import sys
import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot

def play_state(screen, clock, player, asteroids, shots, updatable, drawable):
    
    while(True):
            log_state()
    
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
    
            screen.fill("black")
    
            for member in updatable:
                member.update(dtime)
    
            for member in asteroids:
                if member.collides_width(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()
                
                for shot in shots:
                    if shot.collides_width(member):
                        log_event("asteroid_shot")
                        shot.kill()
                        member.split()
    
            for member in drawable:
                member.draw(screen)
    
            dtime = clock.tick(60) / 1000  # pyright: ignore[reportUndefinedVariable]
            pygame.display.flip()
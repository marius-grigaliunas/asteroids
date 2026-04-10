from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_SHOOT_SPEED, PLAYER_TURN_SPEED, PLAYER_SPEED, SHOT_RADIUS
import pygame

from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown_timer = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dtime):
        self.rotation += PLAYER_TURN_SPEED * dtime

    def move(self, dtime):
        movement_vector = pygame.Vector2(0, 1)
        rotated_vector = movement_vector.rotate(self.rotation)
        self.position += rotated_vector * PLAYER_SPEED * dtime

    def update(self, dtime):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dtime)
        if keys[pygame.K_d]:
            self.rotate(dtime)
        if keys[pygame.K_w]:
            self.move(dtime)
        if keys[pygame.K_s]:
            self.move(-dtime)
        if keys[pygame.K_SPACE]:
            if self.shot_cooldown_timer > 0:
                return
            else:
                self.shoot()
                self.shot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

        self.shot_cooldown_timer -= dtime

    def shoot(self):
        bullet = Shot(self.position.x, self.position.y, SHOT_RADIUS)

        bullet.velocity = pygame.Vector2(0,1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
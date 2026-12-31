import math
import random
import pygame


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, enemy_type=1, speed=1.5, shoot_chance=0.002):
        super().__init__()
        self.enemy_type = enemy_type
        self.speed = speed
        self.shoot_chance = shoot_chance
        self.direction = 1
        self.drop_amount = 28

        size = 42
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        if enemy_type == 1:
            color = (120, 255, 140)
            # simple invader shape
            pygame.draw.rect(self.image, color, (8, 10, 26, 20), border_radius=4)
            pygame.draw.rect(self.image, color, (2, 14, 6, 8))
            pygame.draw.rect(self.image, color, (34, 14, 6, 8))
            pygame.draw.rect(self.image, (20, 40, 20), (14, 16, 5, 5))
            pygame.draw.rect(self.image, (20, 40, 20), (23, 16, 5, 5))
        else:
            color = (255, 140, 140)
            pygame.draw.rect(self.image, color, (6, 8, 30, 24), border_radius=6)
            pygame.draw.polygon(self.image, color, [(10, 32), (21, 40), (32, 32)])
            pygame.draw.rect(self.image, (40, 10, 10), (13, 15, 6, 6))
            pygame.draw.rect(self.image, (40, 10, 10), (23, 15, 6, 6))

        self.rect = self.image.get_rect(topleft=(x, y))
        # movimiento adelante/atrás (vertical oscilatorio)
        self.origin_y = y
        self.vertical_phase = random.uniform(0, math.tau)
        self.vertical_amplitude = 14
        self.vertical_speed = 0.04

    def update(self):
        self.rect.x += self.speed * self.direction
        self.vertical_phase += self.vertical_speed
        self.rect.y = int(self.origin_y + math.sin(self.vertical_phase) * self.vertical_amplitude)

    def maybe_shoot(self):
        if self.enemy_type >= 2 and random.random() < self.shoot_chance:
            return True
        return False

    def edge_hit(self, screen_width):
        return self.rect.left <= 10 or self.rect.right >= screen_width - 10

    def descend(self):
        self.origin_y += self.drop_amount
        self.rect.y = int(self.origin_y + math.sin(self.vertical_phase) * self.vertical_amplitude)
        self.direction *= -1

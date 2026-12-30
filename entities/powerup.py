import random
import pygame


class PowerUp(pygame.sprite.Sprite):
    TYPES = ("points", "speed", "shield")
    COLORS = {
        "points": (90, 255, 120),
        "speed": (90, 180, 255),
        "shield": (255, 230, 90),
    }
    LABELS = {
        "points": "+",
        "speed": "S",
        "shield": "O",
    }

    def __init__(self, x, y, kind=None):
        super().__init__()
        self.kind = kind or random.choice(self.TYPES)
        self.speed = 3
        self.image = pygame.Surface((28, 28), pygame.SRCALPHA)
        color = self.COLORS[self.kind]
        pygame.draw.circle(self.image, color, (14, 14), 13)
        pygame.draw.circle(self.image, (255, 255, 255), (14, 14), 13, 2)
        # label
        font = pygame.font.Font(None, 22)
        text = font.render(self.LABELS[self.kind], True, (20, 20, 20))
        self.image.blit(text, text.get_rect(center=(14, 14)))
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, screen_height):
        self.rect.y += self.speed
        if self.rect.top > screen_height + 20:
            self.kill()

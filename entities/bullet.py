import pygame


class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, speed=-10, color=(255, 255, 120), radius=4, direction=1, image=None):
        super().__init__()
        self.speed = speed
        self.direction = direction  # -1 up, 1 down
        if image is not None:
            self.image = image.copy()
            # Normalize bullet size for gameplay/visibility
            self.image = pygame.transform.smoothscale(self.image, (10, 22))
        else:
            self.image = pygame.Surface((radius * 2, radius * 4), pygame.SRCALPHA)
            pygame.draw.rect(self.image, color, self.image.get_rect(), border_radius=3)
        self.rect = self.image.get_rect(center=(x, y))

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < -20 or self.rect.top > 2000:
            self.kill()


class EnemyBullet(pygame.sprite.Sprite):
    def __init__(self, x, y, speed=6, image=None):
        super().__init__()
        self.speed = speed
        if image is not None:
            self.image = pygame.transform.smoothscale(image.copy(), (10, 22))
        else:
            self.image = pygame.Surface((6, 14), pygame.SRCALPHA)
            pygame.draw.rect(self.image, (255, 120, 120), (0, 0, 6, 14), border_radius=2)
        self.rect = self.image.get_rect(center=(x, y))

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > 2000:
            self.kill()

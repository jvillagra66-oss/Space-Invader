import pygame


class Explosion(pygame.sprite.Sprite):
    def __init__(self, center, max_radius=22, duration=18, frames=None):
        super().__init__()
        self.center = center
        self.max_radius = max_radius
        self.frames = frames or []
        self.duration = duration if not self.frames else len(self.frames)
        self.frame = 0

        if self.frames:
            self.image = self.frames[0]
            self.rect = self.image.get_rect(center=center)
        else:
            self.image = pygame.Surface((max_radius * 2, max_radius * 2), pygame.SRCALPHA)
            self.rect = self.image.get_rect(center=center)

    def update(self):
        if self.frames:
            idx = min(self.frame, len(self.frames) - 1)
            self.image = self.frames[idx]
            self.rect = self.image.get_rect(center=self.center)
            self.frame += 1
            if self.frame >= len(self.frames):
                self.kill()
            return

        self.frame += 1
        self.image.fill((0, 0, 0, 0))
        progress = self.frame / self.duration
        radius = max(2, int(self.max_radius * progress))
        alpha = max(0, int(255 * (1 - progress)))
        color = (255, 200, 80, alpha)
        pygame.draw.circle(self.image, color, (self.max_radius, self.max_radius), radius)
        pygame.draw.circle(self.image, (255, 120, 40, alpha), (self.max_radius, self.max_radius), max(1, radius // 2), 2)
        if self.frame >= self.duration:
            self.kill()

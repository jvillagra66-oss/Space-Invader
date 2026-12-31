import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self, screen_width, screen_height):
        super().__init__()
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.base_speed = 6
        self.speed = self.base_speed
        self.speed_boost_timer = 0
        self.shield = False

        self.image = pygame.Surface((50, 36), pygame.SRCALPHA)
        # simple ship drawing
        pygame.draw.polygon(self.image, (90, 220, 255), [(25, 0), (0, 36), (50, 36)])
        pygame.draw.rect(self.image, (180, 240, 255), (20, 10, 10, 14), border_radius=2)

        self.rect = self.image.get_rect(midbottom=(screen_width // 2, screen_height - 40))
        self.shoot_cooldown = 0

    def update(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        # adelante (arriba) / atrás (abajo)
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += self.speed
        self.rect.clamp_ip(pygame.Rect(0, self.screen_height // 2, self.screen_width, self.screen_height // 2))

        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= 1

        if self.speed_boost_timer > 0:
            self.speed_boost_timer -= 1
            if self.speed_boost_timer == 0:
                self.speed = self.base_speed

    def can_shoot(self):
        return self.shoot_cooldown <= 0

    def shoot(self):
        if self.can_shoot():
            self.shoot_cooldown = 14
            return True
        return False

    def apply_speed_boost(self, duration=360):
        self.speed = int(self.base_speed * 1.8)
        self.speed_boost_timer = duration

    def give_shield(self):
        self.shield = True

    def take_hit(self):
        if self.shield:
            self.shield = False
            return False
        return True

    def draw(self, surface):
        surface.blit(self.image, self.rect)
        if self.shield:
            pygame.draw.ellipse(surface, (255, 230, 90), self.rect.inflate(16, 12), 2)

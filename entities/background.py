import random
import math
import pygame


class Star:
    def __init__(self, width, height):
        self.x = random.randint(0, width)
        self.y = random.randint(0, height)
        self.speed = random.uniform(0.4, 2.0)
        self.radius = random.choice([1, 1, 1, 2, 2, 3])
        self.base = random.randint(120, 220)
        self.phase = random.uniform(0, math.tau)

    def update(self, width, height, t):
        self.y += self.speed
        if self.y > height:
            self.y = 0
            self.x = random.randint(0, width)
        # twinkle brightness
        tw = (math.sin(t * 0.05 + self.phase) + 1) / 2
        self.brightness = min(255, int(self.base + tw * 60))

    def draw(self, surface):
        b = getattr(self, "brightness", self.base)
        color = (b, b, min(255, b + 20))
        pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.radius)


class Planet:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.reset(randomize_y=True)
        self.angle = random.uniform(0, math.tau)
        self.spin = random.uniform(-0.01, 0.01)

    def reset(self, randomize_y=False):
        self.radius = random.randint(24, 54)
        self.x = random.randint(60, max(60, self.width - 60))
        self.y = random.randint(-200, self.height) if randomize_y else -self.radius - random.randint(20, 300)
        self.speed = random.uniform(0.15, 0.45)
        self.color = random.choice([(160, 120, 220), (220, 150, 100), (100, 180, 220), (180, 180, 120)])
        self.ring = random.choice([True, False, False])

    def update(self):
        self.y += self.speed
        self.angle += self.spin
        if self.y - self.radius > self.height + 40:
            self.reset(randomize_y=False)

    def draw(self, surface):
        x, y, r = int(self.x), int(self.y), self.radius
        pygame.draw.circle(surface, self.color, (x, y), r)
        # shade
        shade = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        pygame.draw.circle(shade, (0, 0, 0, 60), (r + 8, r - 4), r)
        surface.blit(shade, (x - r, y - r))
        if self.ring:
            rect = pygame.Rect(0, 0, int(r * 3.2), int(r * 1.0))
            rect.center = (x, y)
            pygame.draw.ellipse(surface, (220, 220, 200), rect, 2)


class Background:
    def __init__(self, width, height, star_count=120):
        self.width = width
        self.height = height
        self.stars = [Star(width, height) for _ in range(star_count)]
        self.planets = [Planet(width, height) for _ in range(2)]
        self.time = 0

    def update(self):
        self.time += 1
        for s in self.stars:
            s.update(self.width, self.height, self.time)
        for p in self.planets:
            p.update()

    def draw(self, surface):
        surface.fill((8, 10, 25))
        for p in self.planets:
            p.draw(surface)
        for s in self.stars:
            s.draw(surface)

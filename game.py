import os
import random
import pygame

from entities.background import Background
from entities.player import Player
from entities.bullet import Bullet, EnemyBullet
from entities.enemy import Enemy
from entities.explosion import Explosion
from entities.powerup import PowerUp


WIDTH, HEIGHT = 1100, 800
FPS = 60

WAVE_CONFIG = [
    # (count_type1, count_type2, enemy_speed, shoot_chance)
    (6, 4, 1.2, 0.0015),
    (7, 5, 1.4, 0.0020),
    (8, 6, 1.6, 0.0025),
    (9, 7, 1.8, 0.0030),
    (10, 8, 2.0, 0.0038),
    (12, 10, 2.3, 0.0045),
]


class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.window = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
        self.screen = pygame.Surface((WIDTH, HEIGHT))
        pygame.display.set_caption("Space Invader")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 40)
        self.small_font = pygame.font.Font(None, 28)
        self.big_font = pygame.font.Font(None, 72)

        self.background = Background(WIDTH, HEIGHT)
        self.explosion_frames = []
        self.background_image = None
        self.bullet_image = None
        self.enemy_bullet_image = None
        self.load_assets()
        self.reset()

    def asset_path(self, *parts):
        return os.path.join(os.path.dirname(__file__), "assets", *parts)

    def load_assets(self):
        # Sounds (optional) - supports both assets/audios and custom ./song folder
        self.snd_shoot = self._load_sound("audios", "shoot.wav") or self._load_sound_from("song", "laser.wav") or self._load_sound_from("song", "explosion.wav")
        self.snd_explosion = self._load_sound("audios", "explosion.wav") or self._load_sound_from("song", "Space Invaders_explosion.wav") or self._load_sound_from("song", "explosion.wav")
        self.snd_powerup = self._load_sound("audios", "powerup.wav")
        self.music_path = (
            self._existing_asset("audios", "music.mp3")
            or self._existing_asset("audios", "music.wav")
            or self._existing_asset_from("song", "music.mp3")
            or self._existing_asset_from("song", "music.wav")
        )

        # Optional images (fallback to drawn sprites)
        # supports assets/images and custom ./picture game folder
        self.player_image = self._load_image("images", "player.png") or self._load_image_from("picture game", "A1.png")
        self.enemy1_image = self._load_image("images", "enemy1.png") or self._load_image_from("picture game", "E1.png")
        self.enemy2_image = self._load_image("images", "enemy2.png") or self._load_image_from("picture game", "SS.png")
        self.bullet_image = self._load_image("images", "bullet.png") or self._load_image_from("picture game", "B1.png")
        self.enemy_bullet_image = self._load_image("images", "enemy_bullet.png") or self._load_image_from("picture game", "B2.png")
        self.background_image = self._load_image("images", "background.png") or self._load_image_from("picture game", "fondo.png")

        # Explosion frames from custom ./explosion game folder (1.png..12.png)
        self.explosion_frames = self._load_explosion_frames("explosion game")

    def asset_path_from(self, *parts):
        # path relative to project root (supports custom folders like 'picture game')
        return os.path.join(os.path.dirname(__file__), *parts)

    def _existing_asset(self, *parts):
        path = self.asset_path(*parts)
        return path if os.path.exists(path) else None

    def _existing_asset_from(self, *parts):
        path = self.asset_path_from(*parts)
        return path if os.path.exists(path) else None

    def _load_sound(self, *parts):
        path = self._existing_asset(*parts)
        if not path:
            return None
        try:
            return pygame.mixer.Sound(path)
        except Exception:
            return None

    def _load_sound_from(self, *parts):
        path = self._existing_asset_from(*parts)
        if not path:
            return None
        try:
            return pygame.mixer.Sound(path)
        except Exception:
            return None

    def _load_image(self, *parts):
        path = self._existing_asset(*parts)
        if not path:
            return None
        try:
            return pygame.image.load(path).convert_alpha()
        except Exception:
            return None

    def _load_image_from(self, *parts):
        path = self._existing_asset_from(*parts)
        if not path:
            return None
        try:
            return pygame.image.load(path).convert_alpha()
        except Exception:
            return None

    def _load_explosion_frames(self, folder_name):
        folder = self.asset_path_from(folder_name)
        if not os.path.isdir(folder):
            return []
        frames = []
        # sort numerically when possible (1.png..12.png)
        def key(name):
            base, _ = os.path.splitext(name)
            return (0, int(base)) if base.isdigit() else (1, name.lower())
        for name in sorted(os.listdir(folder), key=key):
            if not name.lower().endswith('.png'):
                continue
            path = os.path.join(folder, name)
            try:
                img = pygame.image.load(path).convert()
                # Explosion sheets have a dark matte background; use colorkey for transparency.
                img.set_colorkey(img.get_at((0, 0)))
                frames.append(img)
            except Exception:
                continue
        return frames

    def play_sound(self, sound):
        if sound:
            try:
                sound.play()
            except Exception:
                pass

    def start_music(self):
        if self.music_path:
            try:
                pygame.mixer.music.load(self.music_path)
                pygame.mixer.music.set_volume(0.4)
                pygame.mixer.music.play(-1)
            except Exception:
                pass

    def stop_music(self):
        try:
            pygame.mixer.music.stop()
        except Exception:
            pass

    def reset(self):
        self.state = "menu"  # menu, playing, game_over, victory
        self.player = Player(WIDTH, HEIGHT)
        if self.player_image:
            img = pygame.transform.smoothscale(self.player_image, (56, 56))
            rect = img.get_rect(midbottom=self.player.rect.midbottom)
            self.player.image = img
            self.player.rect = rect

        self.player_bullets = pygame.sprite.Group()
        self.enemy_bullets = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.explosions = pygame.sprite.Group()
        self.powerups = pygame.sprite.Group()

        self.score = 0
        self.lives = 3
        self.wave = 1
        self.wave_phase = 1  # 1 = type 1 enemies, 2 = type 2 enemies
        self.combo = 0
        self.combo_timer = 0
        self.max_combo = 0
        self.spawn_wave()
        self.demo_timer = 0
        self.demo_dir = 1
        self.running = True

    def spawn_wave(self):
        self.enemies.empty()
        self.enemy_bullets.empty()
        count1, count2, speed, shoot_chance = WAVE_CONFIG[min(self.wave - 1, len(WAVE_CONFIG) - 1)]
        self.current_wave_config = (count1, count2, speed, shoot_chance)

        # Start with phase 1 (type 1). Phase 2 spawns when phase 1 cleared.
        self.wave_phase = 1
        self._spawn_phase_enemies(enemy_type=1, count=count1, speed=speed, shoot_chance=shoot_chance)

    def _spawn_phase_enemies(self, enemy_type, count, speed, shoot_chance):
        cols = min(10, max(6, count))
        rows = (count + cols - 1) // cols
        start_x = 80
        start_y = 80
        gap_x = 70
        gap_y = 60
        spawned = 0
        for row in range(rows):
            for col in range(cols):
                if spawned >= count:
                    break
                x = start_x + col * gap_x
                y = start_y + row * gap_y
                enemy = Enemy(x, y, enemy_type=enemy_type, speed=speed, shoot_chance=shoot_chance)
                # apply custom images if available
                if enemy_type == 1 and self.enemy1_image:
                    enemy.image = pygame.transform.smoothscale(self.enemy1_image, (42, 42))
                    enemy.rect = enemy.image.get_rect(topleft=(x, y))
                elif enemy_type == 2 and self.enemy2_image:
                    enemy.image = pygame.transform.smoothscale(self.enemy2_image, (42, 42))
                    enemy.rect = enemy.image.get_rect(topleft=(x, y))
                self.enemies.add(enemy)
                spawned += 1

    def next_phase_or_wave(self):
        count1, count2, speed, shoot_chance = self.current_wave_config
        if self.wave_phase == 1:
            self.wave_phase = 2
            # Slightly tougher phase 2
            self._spawn_phase_enemies(enemy_type=2, count=count2, speed=speed + 0.2, shoot_chance=shoot_chance)
        else:
            # Wave cleared
            if self.wave >= len(WAVE_CONFIG):
                self.state = "victory"
                self.stop_music()
            else:
                self.wave += 1
                self.spawn_wave()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.VIDEORESIZE:
                # La ventana se puede agrandar/achicar; el juego se escala a la ventana.
                self.window = pygame.display.set_mode((event.w, event.h), pygame.RESIZABLE)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.state in ("menu", "game_over", "victory"):
                        self.running = False
                    else:
                        self.state = "menu"
                        self.stop_music()
                elif event.key == pygame.K_RETURN and self.state == "menu":
                    self.start_game()
                elif event.key == pygame.K_r and self.state in ("game_over", "victory"):
                    self.reset()
                    self.start_game()
                elif event.key == pygame.K_SPACE and self.state == "playing":
                    self.try_shoot()

    def start_game(self):
        # keep score/lives if coming from fresh reset; reset() sets menu
        self.reset()  # partida limpia
        self.state = "playing"
        self.start_music()

    def try_shoot(self):
        if self.player.shoot():
            bullet = Bullet(self.player.rect.centerx, self.player.rect.top - 6, speed=-11, image=self.bullet_image)
            self.player_bullets.add(bullet)
            self.play_sound(self.snd_shoot)

    def update(self):
        self.background.update()
        if self.state == "menu":
            self.update_menu_demo()
            return
        if self.state != "playing":
            return

        keys = pygame.key.get_pressed()
        self.player.update(keys)

        # hold space to fire
        if keys[pygame.K_SPACE]:
            self.try_shoot()

        self.player_bullets.update()
        self.enemy_bullets.update()
        self.enemies.update()
        self.explosions.update()
        for p in self.powerups:
            p.update(HEIGHT)

        # Enemy edge behavior: if any hits edge, descend all and reverse
        hit_edge = any(e.edge_hit(WIDTH) for e in self.enemies)
        if hit_edge:
            for e in self.enemies:
                e.descend()

        # Enemy shooting
        for e in list(self.enemies):
            if e.maybe_shoot():
                bullet_speed = min(14, 5 + (self.wave - 1) * 0.6 + (self.wave_phase - 1) * 0.2)
                self.enemy_bullets.add(EnemyBullet(e.rect.centerx, e.rect.bottom + 4, speed=bullet_speed, image=self.enemy_bullet_image))

        # Bullet hits enemy
        hits = pygame.sprite.groupcollide(self.enemies, self.player_bullets, True, True)
        for enemy, bullets in hits.items():
            self.explosions.add(Explosion(enemy.rect.center, frames=self.explosion_frames))
            self.play_sound(self.snd_explosion)
            self.register_kill(enemy)

        # Enemy bullet hits player
        if pygame.sprite.spritecollide(self.player, self.enemy_bullets, True):
            self.damage_player()

        # Enemy collides with player
        if pygame.sprite.spritecollide(self.player, self.enemies, True):
            self.damage_player()

        # Enemies reach bottom
        for e in self.enemies:
            if e.rect.bottom >= self.player.rect.top:
                self.state = "game_over"
                self.stop_music()
                break

        # Powerup pickup
        collected = pygame.sprite.spritecollide(self.player, self.powerups, True)
        for p in collected:
            self.apply_powerup(p)

        # Combo timer
        if self.combo_timer > 0:
            self.combo_timer -= 1
            if self.combo_timer == 0:
                self.combo = 0

        # Wave progression
        if not self.enemies:
            self.next_phase_or_wave()

    def register_kill(self, enemy):
        self.combo += 1
        self.combo_timer = 120  # 2 seconds to keep combo
        self.max_combo = max(self.max_combo, self.combo)
        multiplier = min(self.combo, 5)
        base = 10 if enemy.enemy_type == 1 else 20
        self.score += base * multiplier

        # Powerup drop chance
        drop_chance = 0.12
        if random.random() < drop_chance:
            self.powerups.add(PowerUp(enemy.rect.centerx, enemy.rect.centery))

    def apply_powerup(self, powerup):
        self.play_sound(self.snd_powerup)
        if powerup.kind == "points":
            self.score += 50
        elif powerup.kind == "speed":
            self.player.apply_speed_boost(duration=360)
        elif powerup.kind == "shield":
            self.player.give_shield()

    def damage_player(self):
        dead = self.player.take_hit()
        self.explosions.add(Explosion(self.player.rect.center, max_radius=28, duration=22, frames=self.explosion_frames))
        if dead:
            self.lives -= 1
            self.combo = 0
            self.combo_timer = 0
            if self.lives <= 0:
                self.state = "game_over"
                self.stop_music()
            else:
                # respawn player position / brief invulnerability via shield
                self.player.rect.midbottom = (WIDTH // 2, HEIGHT - 40)
                self.player.give_shield()
                self.player.speed_boost_timer = 0
                self.player.speed = self.player.base_speed

    def draw_hud(self):
        score_surf = self.small_font.render(f"Puntaje: {self.score}", True, (240, 240, 240))
        lives_surf = self.small_font.render(f"Vidas: {self.lives}", True, (240, 240, 240))
        wave_surf = self.small_font.render(f"Ola: {self.wave}/6  Fase: {self.wave_phase}/2", True, (240, 240, 240))
        self.screen.blit(score_surf, (16, 12))
        self.screen.blit(lives_surf, (16, 38))
        self.screen.blit(wave_surf, (WIDTH - wave_surf.get_width() - 16, 12))

        if self.combo > 1:
            combo_surf = self.small_font.render(f"Combo x{min(self.combo,5)}", True, (255, 210, 90))
            self.screen.blit(combo_surf, (WIDTH // 2 - combo_surf.get_width() // 2, 12))

        if self.player.shield:
            s = self.small_font.render("ESCUDO", True, (255, 230, 90))
            self.screen.blit(s, (WIDTH // 2 - s.get_width() // 2, 38))

    def update_menu_demo(self):
        # Demo visual en el menú (sin puntaje/vidas reales)
        self.demo_timer += 1
        if not hasattr(self, 'demo_dir'):
            self.demo_dir = 1

        # movimiento automático del jugador
        self.player.rect.x += self.demo_dir * 3
        if self.player.rect.left < 60:
            self.player.rect.left = 60
            self.demo_dir = 1
        elif self.player.rect.right > WIDTH - 60:
            self.player.rect.right = WIDTH - 60
            self.demo_dir = -1

        # disparo automático
        if self.demo_timer % 28 == 0:
            if self.player.shoot():
                self.player_bullets.add(Bullet(self.player.rect.centerx, self.player.rect.top - 6, speed=-11, image=self.bullet_image))

        # mover balas/enemigos/explosiones
        self.player_bullets.update()
        self.enemy_bullets.update()
        self.enemies.update()
        self.explosions.update()

        # mantener enemigos en movimiento suave en demo
        hit_edge = any(e.edge_hit(WIDTH) for e in self.enemies)
        if hit_edge:
            for e in self.enemies:
                e.descend()
                # en demo evitamos que bajen demasiado
                if e.origin_y > 260:
                    e.origin_y = 80

        # disparo enemigo ocasional en demo
        for e in list(self.enemies):
            if random.random() < 0.0015:
                self.enemy_bullets.add(EnemyBullet(e.rect.centerx, e.rect.bottom + 4, speed=5, image=self.enemy_bullet_image))

        # colisiones de demo (sin vidas ni score)
        hits = pygame.sprite.groupcollide(self.enemies, self.player_bullets, True, True)
        for enemy, _ in hits.items():
            self.explosions.add(Explosion(enemy.rect.center, frames=self.explosion_frames))

        # limpiar balas enemigas fuera de pantalla inferior ya lo hace update, pero también cerca del jugador en demo
        for b in list(self.enemy_bullets):
            if b.rect.top > HEIGHT - 90:
                b.kill()

        # si se vacía, rearmar una oleada de muestra
        if not self.enemies:
            self.wave = 1
            self.wave_phase = 1
            self.spawn_wave()

    def draw_menu(self):
        # Dibujar una "partida de ejemplo" detrás del texto
        for bullet in self.player_bullets:
            self.screen.blit(bullet.image, bullet.rect)
        for bullet in self.enemy_bullets:
            self.screen.blit(bullet.image, bullet.rect)
        for enemy in self.enemies:
            self.screen.blit(enemy.image, enemy.rect)
        self.player.draw(self.screen)
        for ex in self.explosions:
            self.screen.blit(ex.image, ex.rect)

        # capa oscura para legibilidad del menú
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 110))
        self.screen.blit(overlay, (0, 0))

        title = self.big_font.render("SPACE INVADER", True, (120, 220, 255))
        hint = self.font.render("Presiona ENTER para jugar", True, (240, 240, 240))
        hint2 = self.small_font.render("Flechas/A-D: mover   ESPACIO: disparar   ESC: salir", True, (200, 200, 200))
        demo = self.small_font.render("DEMO EN VIVO", True, (255, 230, 120))
        self.screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 90)))
        self.screen.blit(demo, demo.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 45)))
        self.screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 10)))
        self.screen.blit(hint2, hint2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60)))

        # show controls/powerups legend
        legend = [
            "Power-ups: Verde = +50 puntos | Azul = Velocidad | Amarillo = Escudo",
            "Mata enemigos seguidos para aumentar el combo",
        ]
        for i, line in enumerate(legend):
            surf = self.small_font.render(line, True, (190, 220, 190))
            self.screen.blit(surf, surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 130 + i * 28)))

    def draw_game_over(self, victory=False):
        title_text = "¡VICTORIA!" if victory else "GAME OVER"
        color = (120, 255, 160) if victory else (255, 120, 120)
        title = self.big_font.render(title_text, True, color)
        score = self.font.render(f"Puntaje final: {self.score}", True, (240, 240, 240))
        combo = self.small_font.render(f"Combo máximo: x{self.max_combo}", True, (240, 240, 240))
        hint = self.small_font.render("R: Reintentar   ESC: Salir", True, (210, 210, 210))
        self.screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 70)))
        self.screen.blit(score, score.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
        self.screen.blit(combo, combo.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 36)))
        self.screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 80)))

    def draw(self):
        if self.background_image:
            if not hasattr(self, '_bg_scaled') or self._bg_scaled.get_size() != self.screen.get_size():
                self._bg_scaled = pygame.transform.smoothscale(self.background_image, self.screen.get_size())
            self.screen.blit(self._bg_scaled, (0, 0))
        else:
            self.background.draw(self.screen)

        if self.state == "menu":
            self.draw_menu()
        else:
            # draw game entities
            for bullet in self.player_bullets:
                self.screen.blit(bullet.image, bullet.rect)
            for bullet in self.enemy_bullets:
                self.screen.blit(bullet.image, bullet.rect)
            for enemy in self.enemies:
                self.screen.blit(enemy.image, enemy.rect)
            for p in self.powerups:
                self.screen.blit(p.image, p.rect)
            self.player.draw(self.screen)
            for ex in self.explosions:
                self.screen.blit(ex.image, ex.rect)
            self.draw_hud()

            if self.state == "game_over":
                self.draw_game_over(victory=False)
            elif self.state == "victory":
                self.draw_game_over(victory=True)

        # Escala la superficie base (1100x800) al tamaño actual de la ventana
        window_size = self.window.get_size()
        if window_size != self.screen.get_size():
            scaled = pygame.transform.smoothscale(self.screen, window_size)
            self.window.blit(scaled, (0, 0))
        else:
            self.window.blit(self.screen, (0, 0))
        pygame.display.flip()

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            self.handle_events()
            self.update()
            self.draw()
        pygame.quit()

import pygame
import settings
from pathlib import Path
import math 


class Player:

    def __init__(self):
        self.is_moving = False
        self.idle_timer = 0
        self.x = 400
        self.y = 300
        self.speed = settings.PLAYER_SPEED
        self.health = settings.PLAYER_HEALTH

        base_dir = Path(__file__).resolve().parent

        image_path = base_dir / "assets" / "images" / "player.png"

        self.image = pygame.image.load(
            str(image_path)
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (settings.PLAYER_WIDTH, settings.PLAYER_HEIGHT)
        )

        self.walk_animation = {
            "right": Animation(self.load_frames("side_a"), 0.12),
            "left": Animation(self.load_frames("side_b"), 0.12),
            "up": Animation(self.load_frames("back_idle"), 0.12),
            "down": Animation(self.load_frames("front_idle"), 0.12)
        }

        self.facing = "down"

        self.walls = []

    def load_frames(self, grupo):
        frames = []

        base_dir = Path(__file__).resolve().parent
        frames_dir = base_dir / "assets" / "images" / "walk"

        for i in range(4):
            path = frames_dir / f"{grupo}_{i}.png"

            image = pygame.image.load(str(path)).convert_alpha()
            image = pygame.transform.scale(
                image,
                (settings.PLAYER_WIDTH, settings.PLAYER_HEIGHT)
            )

            frames.append(image)
        return frames
    

    def draw(self, screen):
        image = self.image

        if self.is_moving:
            image = self.walk_animation[self.facing].get_image()


        offset_y = 0

        if not self.is_moving:
            offset_y = math.sin(self.idle_timer * 4) * 2


        screen.blit(
            image,
            (self.x, self.y + offset_y)
        )


    def move(self, dt):
        keys = pygame.key.get_pressed()

        direction = pygame.Vector2(0, 0)

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction.x -= 1

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction.x += 1

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            direction.y -= 1

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            direction.y += 1

        if direction.length() > 0:
            direction = direction.normalize()

        self.x += direction.x * self.speed * dt

        player_rect = pygame.Rect(
            self.x, self.y,
            settings.PLAYER_WIDTH,
            settings.PLAYER_HEIGHT
        )

        for parede in self.walls:
            if player_rect.colliderect(parede):
                if direction.x > 0:
                    player_rect.right = parede.left
                elif direction.x <0:
                    player_rect.left = parede.right

                self.x = player_rect.x

        self.y += direction.y * self.speed * dt

        player_rect = pygame.Rect(
            self.x, self.y,
            settings.PLAYER_WIDTH,
            settings.PLAYER_HEIGHT
        )

        for parede in self.walls:
            if player_rect.colliderect(parede):
                if direction.y > 0:
                    player_rect.bottom = parede.top
                elif direction.y < 0:
                    player_rect.top = parede.bottom

                self.y = player_rect.y

        self.x = max(0, min(self.x, settings.TELA_LARGURA - settings.PLAYER_WIDTH))
        self.y = max(0, min(self.y, settings.TELA_ALTURA - settings.PLAYER_HEIGHT))
        self.is_moving = direction.length() > 0

        if direction.x > 0:
            self.facing = "right"
        elif direction.x < 0:
            self.facing = "left"
        elif direction.y < 0:
            self.facing = "up"
        elif direction.y > 0:
            self.facing = "down"

    def update(self, dt): 
        if not self.is_moving:
            self.idle_timer += dt
        else:
            self.idle_timer = 0
        if self.is_moving:
            self.walk_animation[self.facing]. update(dt)
        else:
            self.idle_timer += dt

class Animation: 
    def __init__(self, frames, animation_speed):
        self.frames = frames
        self.animation_speed = animation_speed

        self.current_frame = 0
        self.animation_timer = 0 

    def update(self, dt):
        self.animation_timer += dt

        if self.animation_timer >= self.animation_speed:
            self.animation_timer = 0

            self.current_frame += 1 

            if self.current_frame >= len(self.frames):
                self.current_frame = 0

    def get_image(self):
        return self.frames[self.current_frame]
    
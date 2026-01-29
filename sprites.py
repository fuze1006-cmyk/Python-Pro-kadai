import random
import pygame

class Player(pygame.sprite.Sprite):
    """プレイヤーのクラス（WASD移動）"""
    def __init__(self, screen_width, screen_height):
        super().__init__()
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.image = pygame.Surface((40, 40))
        self.image.fill((50, 200, 50)) # 緑
        self.rect = self.image.get_rect(center=(screen_width // 2, screen_height // 2))
        self.speed = 6

    def update(self):
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
        dy = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])
        self.rect.x += dx * self.speed
        self.rect.y += dy * self.speed
        self.rect.clamp_ip(pygame.Rect(0, 0, self.screen_width, self.screen_height))

    def get_grazing_rect(self):
        return self.rect.inflate(20, 20)

class Enemy(pygame.sprite.Sprite):
    """四方から迫り来る敵のクラス"""
    def __init__(self, screen_width, screen_height):
        super().__init__()
        self.sw, self.sh = screen_width, screen_height
        self.image = pygame.Surface((30, 30))
        self.image.fill((200, 50, 50)) # 赤
        self.rect = self.image.get_rect()
        
        # 出現場所を 0:上, 1:下, 2:左, 3:右 からランダムに選ぶ
        side = random.randint(0, 3)
        speed_val = random.randint(3, 6)

        if side == 0: # 上から下へ
            self.rect.x, self.rect.y = random.randint(0, self.sw), -30
            self.vx, self.vy = 0, speed_val
        elif side == 1: # 下から上へ
            self.rect.x, self.rect.y = random.randint(0, self.sw), self.sh + 30
            self.vx, self.vy = 0, -speed_val
        elif side == 2: # 左から右へ
            self.rect.x, self.rect.y = -30, random.randint(0, self.sh)
            self.vx, self.vy = speed_val, 0
        else: # 右から左へ
            self.rect.x, self.rect.y = self.sw + 30, random.randint(0, self.sh)
            self.vx, self.vy = -speed_val, 0

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy
        # 画面外に完全に出たら消去
        if (self.rect.x < -100 or self.rect.x > self.sw + 100 or 
            self.rect.y < -100 or self.rect.y > self.sh + 100):
            self.kill()
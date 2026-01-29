import pygame
from sprites import Player, Enemy
from ranking_manager import RankingManager
from ui_manager import UIManager

class Game:
    def __init__(self, screen):
        self.width, self.height = screen.get_size()
        self.ranking = RankingManager()
        self.ui = UIManager(screen)
        self.reset_game()

    def reset_game(self):
        self.state, self.score, self.rank, self.enemy_timer = "PLAYING", 0, 0, 0
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.player = Player(self.width, self.height)
        self.all_sprites.add(self.player)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT: return False
            if event.type == pygame.KEYDOWN:
                if self.state == "GAMEOVER" and event.key == pygame.K_r: self.reset_game()
                if event.key == pygame.K_ESCAPE: return False
        return True

    def update(self):
        if self.state != "PLAYING": return
        self.enemy_timer += 1
        # 出現頻度を調整（15フレームに1回）
        if self.enemy_timer > 15:
            e = Enemy(self.width, self.height)
            self.all_sprites.add(e); self.enemies.add(e)
            self.enemy_timer = 0
        self.all_sprites.update()
        self._check_collision()
        self.score += 5 # 生存スコアを少し控えめに（スレスレ重視）

    def _check_collision(self):
        if pygame.sprite.spritecollide(self.player, self.enemies, False):
            self.state = "GAMEOVER"
            self.rank = self.ranking.update_and_get_rank(self.score)
        
        graze = self.player.get_grazing_rect()
        for e in self.enemies:
            if graze.colliderect(e.rect): self.score += 100

    def draw(self):
        self.ui.draw_all(self.score, self.state, self.rank, self.all_sprites)
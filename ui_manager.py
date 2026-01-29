import pygame

class UIManager:
    """文字やUIの表示を専門に担当するクラス"""
    def __init__(self, screen):
        self.screen = screen
        self.width, self.height = screen.get_size()
        # フォントサイズを使い分け
        self.font = pygame.font.SysFont(None, 36)        # 通常用
        self.mid_font = pygame.font.SysFont(None, 50)    # スコア用
        self.large_font = pygame.font.SysFont(None, 80)  # タイトル用

    def draw_all(self, score, state, rank, sprites):
        self.screen.fill((30, 30, 30))
        sprites.draw(self.screen)
        
        # プレイ中のスコア表示（左上）
        self._draw_score(score)
        
        # ゲームオーバー時の表示
        if state == "GAMEOVER":
            self._draw_gameover_ui(score)
            
        pygame.display.flip()

    def _draw_score(self, score):
        txt = self.font.render(f"Score: {score}", True, (255, 255, 255))
        self.screen.blit(txt, (10, 10))

    def _draw_gameover_ui(self, score):
        """ゲームオーバー時の画面中央の文字"""
        # 1. GAME OVER (赤色・大)
        go_txt = self.large_font.render("GAME OVER", True, (255, 0, 0))
        go_rect = go_txt.get_rect(center=(self.width//2, self.height//2 - 60))
        
        # 2. 今回のスコア (黄色・中)
        res_txt = self.mid_font.render(f"YOUR SCORE: {score}", True, (255, 255, 0))
        res_rect = res_txt.get_rect(center=(self.width//2, self.height//2 + 10))
        
        # 3. 操作案内 (灰色・小)
        re_txt = self.font.render("Press 'R' to Retry / ESC to Quit", True, (200, 200, 200))
        re_rect = re_txt.get_rect(center=(self.width//2, self.height//2 + 70))
        
        self.screen.blit(go_txt, go_rect)
        self.screen.blit(res_txt, res_rect)
        self.screen.blit(re_txt, re_rect)
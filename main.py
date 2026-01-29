import pygame
import sys
from game import Game

def main():
    pygame.init()
    screen = pygame.display.set_mode((600, 400))
    pygame.display.set_caption("Square Dodge")
    
    # Pygameの時計をここで作る
    clock = pygame.time.Clock()
    game = Game(screen)
    
    while True:
        # 1. イベント処理（終了判定など）
        if not game.handle_events():
            break
            
        # 2. 更新処理
        game.update()
        
        # 3. 描画処理
        game.draw()
        
        # 4. フレームレートの固定
        clock.tick(60)
        
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
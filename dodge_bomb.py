import os
import sys
import random
import pygame as pg
import time


WIDTH, HEIGHT = 1100, 650
DELTA = {
        pg.K_UP:(0,-5), 
        pg.K_DOWN:(0,+5),
        pg.K_LEFT:(-5,0),
        pg.K_RIGHT:(+5,0),
    }
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:  # 横方向判定
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:  # 縦方向判定
        tate = False
    return yoko, tate


def gameover(screen: pg.Surface):
    Surface = pg.Surface((1100, 650))
    Surface.fill(0,0,0)
    Surface.set_alpha(200)
    font = pg.font.Font(None,80)
    txt_surface = font.render("Game Over",True,(250,250,250))  #フォントの大きさ
    Surface.blit(txt_surface,[420,250])
    koukaton_img = pg.image.load("fig/8.png").convert_alpha()
    Surface.blit(koukaton_img,[320,250])   #左のこうかとん
    Surface.blit(koukaton_img,[820,250])   #右のこうかとん
    screen.blit(Surface,[0,0])
    pg.display.update()  #画面を最新の状態に更新
    time.sleep(5)   #5秒後に消える
    
    
def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200

   
# def init_bb_imgs():
#     tuple[list[pg.Surface], list[int]]

    bb_img = pg.Surface((20, 20))  # 爆弾用の空のSurface
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)  # 半径10の赤い円を描画
    bb_img.set_colorkey((0, 0, 0))
    bb_rct = bb_img.get_rect()  # 爆弾Rect
    bb_rct.centerx = random.randint(0, WIDTH)  # 横初期座標
    bb_rct.centery = random.randint(0, HEIGHT)  # 縦初期座標
    vx, vy = +5, +5
 
    
    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
            if kk_rct.colliderect(bb_rct):# こうかとんRectと爆弾Rectが重なったら
                gameover(screen)  #関数の呼び出し
                print("ゲームオーバー")
                return
        screen.blit(bg_img, [0, 0]) 


        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
            # if key_lst[pg.K_UP]:
            #     sum_mv[1] -= 5
            # if key_lst[pg.K_DOWN]:
            #     sum_mv[1] += 5
            # if key_lst[pg.K_LEFT]:
            #     sum_mv[0] -= 5
            # if key_lst[pg.K_RIGHT]:
            #     sum_mv[0] += 5
        for key,mv in DELTA.items():
                if key_lst[key]:
                    sum_mv[0] += mv[0]  #横方向の移動量
                    sum_mv[1] += mv[1]  #縦方向の移動量
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True, True):
                kk_rct.move_ip(-sum_mv[0], -sum_mv[1])
        screen.blit(kk_img, kk_rct)
            
            
        bb_rct.move_ip(vx,vy)
        yoko, tate = check_bound(bb_rct)    
        if not yoko:  # 横方向にはみ出ていたら
            vx *= -1
        if not tate:  # 縦方向にはみ出ていたら
                vy *= -1
        screen.blit(bb_img, bb_rct)
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()

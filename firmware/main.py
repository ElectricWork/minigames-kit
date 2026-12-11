# ミニゲーム集  メインメニュー
#   メニュー : A=次のゲーム  B=スタート
#   プレイ中 : A+B 同時長押しでメニューに戻る
#   メニューで A+B 同時長押し : ハイスコアをリセット
import time
from hw import oled, inp, led, Frame, W, H, BLUE, YELLOW, WHITE, OFF, center_text
import scores
import game_dodge
import game_jump
import game_flappy

GAMES = [game_dodge, game_jump, game_flappy]
TITLE = "MINI GAMES"


def splash():
    led(*BLUE)
    for y in range(-8, 21, 2):
        oled.fill(0)
        center_text(TITLE, y)
        oled.show()
        time.sleep_ms(20)
    center_text("RP2040", 40)
    oled.show()
    time.sleep_ms(900)
    led(*OFF)


def menu(sel):
    fr = Frame(50)
    inp.wait_release()
    while True:
        inp.update()
        if inp.exit:
            scores.reset()
            oled.fill(0)
            center_text("SCORES", 20)
            center_text("CLEARED", 32)
            oled.show()
            led(*WHITE)
            time.sleep_ms(1000)
            led(*OFF)
            inp.wait_release()
            continue
        if inp.a_just and not inp.b:
            sel = (sel + 1) % len(GAMES)
        if inp.b_just and not inp.a:
            return sel

        oled.fill(0)
        center_text(TITLE, 0)
        oled.hline(0, 10, W, 1)
        for i, g in enumerate(GAMES):
            y = 15 + i * 12
            if i == sel:
                oled.fill_rect(0, y - 2, W, 11, 1)
                c = 0
            else:
                c = 1
            oled.text(g.NAME, 6, y, c)
            hs = str(scores.best(g.NAME))
            oled.text(hs, W - 6 - len(hs) * 8, y, c)
        oled.text("A:NEXT B:START", 8, 55, 1)
        oled.show()
        fr.wait()


def ready(game):
    oled.fill(0)
    center_text(game.NAME, 12)
    center_text(game.HELP, 30)
    center_text("READY", 46)
    oled.show()
    time.sleep_ms(1300)
    inp.update()


def game_over(game, score, new_best):
    led(*(YELLOW if new_best else OFF))
    oled.fill(0)
    center_text("GAME OVER", 4)
    center_text("SCORE " + str(score), 20)
    if new_best:
        center_text("NEW RECORD!", 32)
    else:
        center_text("BEST " + str(scores.best(game.NAME)), 32)
    center_text("A:RETRY B:MENU", 52)
    oled.show()
    time.sleep_ms(600)          # 連打で即リトライしないように
    inp.wait_release()
    while True:
        inp.update()
        if inp.a_just:
            led(*OFF)
            return True
        if inp.b_just:
            led(*OFF)
            return False
        time.sleep_ms(20)


def main():
    splash()
    sel = 0
    while True:
        sel = menu(sel)
        game = GAMES[sel]
        while True:
            ready(game)
            score = game.play()
            if score is None:       # 長押しでメニューへ
                break
            new_best = scores.submit(game.NAME, score)
            if not game_over(game, score, new_best):
                break


main()

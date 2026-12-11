# DODGE: 上から落ちてくる岩をよける
# A=左  B=右(押しっぱなしで移動)
import random
from hw import oled, inp, led, Frame, W, H, BLUE, YELLOW, OFF
from hw import make_sprite, draw_sprite, crash, hit

NAME = "DODGE"
HELP = "A:LEFT B:RIGHT"

SHIP = make_sprite([
    "....#....",
    "...###...",
    "..#####..",
    ".##.#.##.",
    "#########",
])
PW, PH = 9, 5
TOP = 10  # 上のスコア表示エリア


def play():
    fr = Frame(33)
    px = (W - PW) // 2
    py = H - PH
    rocks = []          # [x, y*10, size, speed*10]
    score = 0
    spawn = 0
    led(*BLUE)
    while True:
        inp.update()
        if inp.exit:
            led(*OFF)
            return None
        if inp.a:
            px -= 3
        if inp.b:
            px += 3
        px = max(0, min(W - PW, px))

        level = score // 15
        spawn -= 1
        if spawn <= 0:
            s = random.randint(3, 7)
            sp = 12 + level * 3 + random.randint(0, 10)
            rocks.append([random.randint(0, W - s), (TOP - s) * 10, s, sp])
            spawn = max(4, 14 - level)

        alive = []
        for r in rocks:
            r[1] += r[3]
            y = r[1] // 10
            if y >= H:
                score += 1
                if score % 10 == 0:
                    led(*YELLOW)
                continue
            if hit(px + 1, py + 1, PW - 2, PH - 1, r[0], y, r[2], r[2]):
                crash()
                return score
            alive.append(r)
        rocks = alive
        if score % 10 == 1:
            led(*BLUE)

        oled.fill(0)
        oled.text(str(score), 0, 0, 1)
        oled.hline(0, TOP - 2, W, 1)
        for r in rocks:
            y = r[1] // 10
            if y >= TOP:
                oled.fill_rect(r[0], y, r[2], r[2], 1)
        draw_sprite(SHIP, px, py)
        oled.show()
        fr.wait()

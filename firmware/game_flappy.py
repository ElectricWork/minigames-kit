# FLAPPY: ボタンで羽ばたいて土管のすき間をくぐる
# A または B = 羽ばたく
import random
from hw import oled, inp, led, Frame, W, H, BLUE, YELLOW, OFF
from hw import make_sprite, draw_sprite, crash, hit

NAME = "FLAPPY"
HELP = "A/B:FLAP"

BIRD = make_sprite([
    ".###..",
    "#.#.#.",
    "######",
    "#####.",
    ".###..",
])
BW, BH = 6, 5
BX = 28
PIPE_W = 10


def play():
    fr = Frame(33)
    by = H / 2
    vy = 0.0
    pipes = []          # [x(float), gap_top, scored, gap]
    score = 0
    next_pipe = 0.0
    led(*BLUE)
    while True:
        inp.update()
        if inp.exit:
            led(*OFF)
            return None
        if inp.a_just or inp.b_just:
            vy = -2.4
        vy = min(vy + 0.22, 3.5)
        by += vy

        speed = 1.4 + min(score, 40) * 0.03
        gap = max(20, 28 - score // 5)

        next_pipe -= speed
        if next_pipe <= 0:
            pipes.append([float(W), random.randint(4, H - gap - 4), False, gap])
            next_pipe = 52.0

        if by < 0 or by + BH > H:
            crash()
            return score

        alive = []
        for p in pipes:
            p[0] -= speed
            x = int(p[0])
            if x + PIPE_W < 0:
                continue
            g_top = p[1]
            gap_p = p[3]
            if hit(BX + 1, int(by) + 1, BW - 2, BH - 2, x, 0, PIPE_W, g_top) or \
               hit(BX + 1, int(by) + 1, BW - 2, BH - 2, x, g_top + gap_p, PIPE_W, H):
                crash()
                return score
            if not p[2] and x + PIPE_W < BX:
                p[2] = True
                score += 1
                led(*YELLOW)
            alive.append(p)
        pipes = alive
        if score and pipes and pipes[0][0] < BX - 20:
            led(*BLUE)

        oled.fill(0)
        for p in pipes:
            x = int(p[0])
            g = p[3]
            oled.fill_rect(x, 0, PIPE_W, p[1], 1)
            oled.fill_rect(x, p[1] + g, PIPE_W, H - p[1] - g, 1)
        draw_sprite(BIRD, BX, int(by))
        oled.fill_rect(0, 0, len(str(score)) * 8 + 2, 9, 0)
        oled.text(str(score), 1, 1, 1)
        oled.show()
        fr.wait()

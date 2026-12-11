# JUMP: 走りながら障害物をジャンプでよける
# A または B = ジャンプ
import random
from hw import oled, inp, led, Frame, W, H, BLUE, YELLOW, OFF
from hw import make_sprite, draw_sprite, crash, hit

NAME = "JUMP"
HELP = "A/B:JUMP"

RUN1 = make_sprite([
    "..###.",
    "..#.##",
    "..####",
    "#.##..",
    "#####.",
    ".####.",
    "..##..",
    "..#.#.",
    "..#..#",
])
RUN2 = make_sprite([
    "..###.",
    "..#.##",
    "..####",
    "#.##..",
    "#####.",
    ".####.",
    "..##..",
    "..##..",
    ".#..#.",
])
PW, PH = 6, 9
GROUND = 56
PX = 14


def play():
    fr = Frame(33)
    py = float(GROUND - PH)
    vy = 0.0
    obs = []            # [x(float), w, h]
    dist = 0
    gap = 40
    speed = 2.0
    t = 0
    led(*BLUE)
    while True:
        inp.update()
        if inp.exit:
            led(*OFF)
            return None
        on_ground = py >= GROUND - PH
        if on_ground and (inp.a_just or inp.b_just):
            vy = -4.2
        vy += 0.35
        py += vy
        if py >= GROUND - PH:
            py = float(GROUND - PH)
            vy = 0.0

        score = dist // 10
        speed = 2.0 + score / 60
        dist += 1
        t += 1
        if score and score % 50 == 0:
            led(*YELLOW)
        elif score % 50 == 5:
            led(*BLUE)

        gap -= speed
        if gap <= 0:
            if random.randint(0, 3) == 0:
                obs.append([float(W), 10, 5])        # 低くて長い
            else:
                obs.append([float(W), random.randint(3, 6), random.randint(7, 12)])
            gap = random.randint(45, 90)

        alive = []
        for o in obs:
            o[0] -= speed
            if o[0] + o[1] < 0:
                continue
            if hit(PX + 1, int(py) + 1, PW - 2, PH - 1,
                   int(o[0]), GROUND - o[2], o[1], o[2]):
                crash()
                return score
            alive.append(o)
        obs = alive

        oled.fill(0)
        oled.text(str(score), 0, 0, 1)
        oled.hline(0, GROUND, W, 1)
        for i in range((t * 2) % 16, W, 16):   # 地面の模様
            oled.pixel(W - i, GROUND + 3, 1)
        for o in obs:
            oled.fill_rect(int(o[0]), GROUND - o[2], o[1], o[2], 1)
        if on_ground:
            draw_sprite(RUN1 if (t // 4) % 2 else RUN2, PX, int(py))
        else:
            draw_sprite(RUN1, PX, int(py))
        oled.show()
        fr.wait()

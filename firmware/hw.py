# ハードウェア設定(ピン番号を変えたいときはここだけ直す)
import time
from machine import Pin, I2C
import ssd1306

try:
    import neopixel
except ImportError:
    neopixel = None

# ---- ピン割り当て ----
PIN_SDA = 26     # OLED SDA
PIN_SCL = 27     # OLED SCK (SCLと書かれている場合も同じ)
PIN_A = 14       # ボタンA
PIN_B = 15       # ボタンB
PIN_LED = 16     # 基板上のRGB LED (WS2812)

W, H = 128, 64

i2c = I2C(1, sda=Pin(PIN_SDA), scl=Pin(PIN_SCL), freq=400000)


def _oled_addr():
    # OLEDの個体差(0x3C / 0x3D)を自動判別
    try:
        found = i2c.scan()
    except OSError:
        found = []
    for a in (0x3C, 0x3D):
        if a in found:
            return a
    return 0x3C


oled = ssd1306.SSD1306_I2C(W, H, i2c, addr=_oled_addr())


# ---- RGB LED ----
# RP2040-Zeroは個体によって赤と緑の並びが違うことがあるため、
# 赤=緑が同じ値になる色(青・黄・白)だけを使っている。
_np = neopixel.NeoPixel(Pin(PIN_LED), 1) if neopixel else None


def led(r, g, b):
    if _np:
        _np[0] = (r, g, b)
        _np.write()


BLUE = (0, 0, 24)
YELLOW = (20, 20, 0)
WHITE = (30, 30, 30)
OFF = (0, 0, 0)


# ---- ボタン ----
class Input:
    EXIT_MS = 800  # A+B同時長押しでメニューに戻るまでの時間

    def __init__(self):
        self._pa = Pin(PIN_A, Pin.IN, Pin.PULL_UP)
        self._pb = Pin(PIN_B, Pin.IN, Pin.PULL_UP)
        self.a = self.b = False
        self.a_just = self.b_just = False
        self.exit = False
        self._both_since = None
        self._latched = False

    def update(self):
        a = self._pa.value() == 0
        b = self._pb.value() == 0
        self.a_just = a and not self.a
        self.b_just = b and not self.b
        self.a, self.b = a, b
        self.exit = False
        if a and b:
            now = time.ticks_ms()
            if self._both_since is None:
                self._both_since = now
            elif not self._latched and time.ticks_diff(now, self._both_since) >= self.EXIT_MS:
                self.exit = True
                self._latched = True
        else:
            self._both_since = None
            if not a and not b:
                self._latched = False

    def wait_release(self):
        while self._pa.value() == 0 or self._pb.value() == 0:
            time.sleep_ms(10)
        self.update()


inp = Input()


# ---- フレーム調整 ----
class Frame:
    def __init__(self, ms=33):
        self.ms = ms
        self.t = time.ticks_ms()

    def wait(self):
        d = time.ticks_diff(time.ticks_add(self.t, self.ms), time.ticks_ms())
        if d > 0:
            time.sleep_ms(d)
        self.t = time.ticks_ms()


# ---- 描画ヘルパー ----
def make_sprite(rows):
    pts = []
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c == "#":
                pts.append((x, y))
    return pts


def draw_sprite(pts, x, y):
    px = oled.pixel
    for dx, dy in pts:
        px(x + dx, y + dy, 1)


def center_text(s, y):
    oled.text(s, (W - len(s) * 8) // 2, y, 1)


def crash():
    # ゲームオーバー演出
    led(*WHITE)
    for i in range(4):
        oled.invert(i % 2 == 0)
        time.sleep_ms(90)
    oled.invert(False)
    led(*OFF)


def hit(ax, ay, aw, ah, bx, by, bw, bh):
    return ax < bx + bw and bx < ax + aw and ay < by + bh and by < ay + ah

# ミニゲーム集キット(RP2040-Zero + 0.96インチOLED)

USBを挿すだけで遊べる、手のひらサイズのミニゲーム機キットです。

- 商品ページ:https://electricwork.github.io/minigames-kit/
- 説明書(Web版):https://electricwork.github.io/minigames-kit/manual/
- 収録ゲーム:DODGE / JUMP / FLAPPY(ハイスコア保存つき)

## 中身

| フォルダ | 内容 |
|---|---|
| `index.html` ほか | Web説明書(GitHub Pagesで公開) |
| `firmware/` | 本体に入っているMicroPythonのプログラム |

## 配線

| 部品 | ピン | RP2040-Zero |
|---|---|---|
| OLED | GND | GND |
| OLED | VDD | 3V3 |
| OLED | SCK | GP27 |
| OLED | SDA | GP26 |
| ボタンA(左) | - | GP14 |
| ボタンB(右) | - | GP15 |
| ボタン共通 | - | GND |

## 書き込み方

1. [MicroPython(RPI_PICO)](https://micropython.org/download/RPI_PICO/) の `.uf2` を、BOOTボタンを押しながらUSBを挿して出てくる `RPI-RP2` ドライブにコピー
2. `pip install mpremote`
3. `firmware` フォルダで以下を実行

```
mpremote cp ssd1306.py hw.py scores.py game_dodge.py game_jump.py game_flappy.py main.py : + reset
```

## 改造

[Thonny](https://thonny.org/) で本体を開くと、ファイルを直接編集できます。
- 各ゲームの速さ・難しさ:`game_*.py`
- 新しいゲームを追加:`game_*.py` を作り、`main.py` の `GAMES` に追加
- ピン番号:`hw.py`
# -minigames-kit

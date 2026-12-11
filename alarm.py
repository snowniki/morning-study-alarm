"""
朝勉アラーム
朝イチの勉強を終えるまで止まらない音楽アラーム
"""
import time

import pygame

# ===== 設定 =====
MUSIC_FILE = "music.mp3"  # 流す音楽ファイル（このファイルと同じフォルダに置く）


def start_music(path):
    """音楽を無限ループで再生し始める"""
    pygame.mixer.init()
    pygame.mixer.music.load(path)
    pygame.mixer.music.play(loops=-1)


def stop_music():
    """3秒かけてフェードアウトして止める"""
    pygame.mixer.music.fadeout(3000)
    time.sleep(3)
    pygame.mixer.quit()


def main():
    start_music(MUSIC_FILE)
    input("音楽が流れています。Enterキーを押すと止まります。")
    stop_music()
    print("止まりました。")


if __name__ == "__main__":
    main()
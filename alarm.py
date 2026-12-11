"""
朝勉アラーム
朝イチの勉強を終えるまで止まらない音楽アラーム
"""
import ctypes
import datetime
import os
import sys
import time

import pygame

# ===== 設定 =====
ALARM_TIME = "07:00"      # 鳴らす時刻（24時間表記）
MUSIC_FILE = "music.mp3"  # 流す音楽ファイル（このファイルと同じフォルダに置く）
TEST_MODE = True          # True: 時刻を待たずに10秒後に鳴らす
SILENT_MODE = True        # True: 音を出さず、画面の表示だけで動作確認する


def prevent_sleep():
    """このプログラムが動いている間、Windowsが自動でスリープしないようにする。
    プログラムが終了すると、自動で元の設定に戻る。"""
    if sys.platform != "win32":
        return
    ES_CONTINUOUS = 0x80000000
    ES_SYSTEM_REQUIRED = 0x00000001
    result = ctypes.windll.kernel32.SetThreadExecutionState(
        ES_CONTINUOUS | ES_SYSTEM_REQUIRED
    )
    if result == 0:
        print("※スリープ防止の設定に失敗しました。PCの電源設定を確認してください。")


def next_alarm_datetime(alarm_time):
    """"07:00" のような文字列から、次にその時刻になる日時を作る。
    今日のその時刻をもう過ぎていたら、明日の同じ時刻にする。"""
    now = datetime.datetime.now()
    hour, minute = map(int, alarm_time.split(":"))
    alarm = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if alarm <= now:
        alarm += datetime.timedelta(days=1)
    return alarm


def wait_until(target):
    """target の日時になるまで待つ"""
    while True:
        remaining = (target - datetime.datetime.now()).total_seconds()
        if remaining <= 0:
            return
        time.sleep(min(remaining, 30))  # 長くても30秒ごとに時刻を確認し直す


def start_music(path):
    """音楽を無限ループで再生し始める"""
    if SILENT_MODE:
        print("♪ 音楽が流れ始めました（サイレントモード）")
        return
    pygame.mixer.init()
    pygame.mixer.music.load(path)
    pygame.mixer.music.play(loops=-1)


def stop_music():
    """3秒かけてフェードアウトして止める"""
    if SILENT_MODE:
        print("♪ 音楽が止まりました（サイレントモード）")
        return
    pygame.mixer.music.fadeout(3000)
    time.sleep(3)
    pygame.mixer.quit()


def main():
    if not SILENT_MODE and not os.path.exists(MUSIC_FILE):
        print(f"音楽ファイル {MUSIC_FILE} が見つかりません。同じフォルダに置いてください。")
        return

    prevent_sleep()

    if TEST_MODE:
        alarm = datetime.datetime.now() + datetime.timedelta(seconds=10)
        print("【テストモード】10秒後に鳴ります。")
    else:
        alarm = next_alarm_datetime(ALARM_TIME)
        print(f"{alarm:%m月%d日 %H:%M} に鳴ります。")

    wait_until(alarm)
    start_music(MUSIC_FILE)
    input("Enterキーを押すと止まります。")
    stop_music()
    print("止まりました。")


if __name__ == "__main__":
    main()

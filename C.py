'''
Author: mzkless 1143170434@qq.com
Date: 2025-08-28 18:06:48
LastEditors: mzkless 1143170434@qq.com
LastEditTime: 2025-09-10 12:27:01
FilePath: \vibes_bot\C.py
Description: 

Copyright (c) 2025 by ${git_name_email}, All Rights Reserved. 
'''
from pywinauto import Desktop
import time

windows = Desktop(backend="win32").windows(title_re="Vibes - The Pudgy Penguins TCG .*")
print(f"监测到 {len(windows)} ")
for i, w in enumerate(windows):
    print(f"窗口 {i}: {w.window_text()}")

if len(windows) < 2:
    print("确认")
    exit(1)

try:
    windows[0].move_window(x=0, y=0, width=1280, height=720, repaint=True)
    windows[1].move_window(x=640, y=0, width=1280, height=720, repaint=True)
    print("移动成功")
except Exception as e:
    print("失败:", e)

time.sleep(2)

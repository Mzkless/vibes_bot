import pyautogui
import time
import random


def surrender_both_screens():
    # 随机选择先投降的屏幕，left 或 right
    first = random.choice(["left", "right"])
    
    if first == "left":
        # 先左屏
        click_at(LEFT_SCREEN, delay=1)
        click_at(LEFT_SETTING, delay=3)
        click_at(LEFT_CONCEDE1, delay=3)
        click_at(LEFT_CONCEDE2, delay=3)
        click_at(RIGHT_SCREEN, delay=1)
        click_at(RIGHT_RETURN, delay=3)
    else:
        # 先右屏
        click_at(RIGHT_SCREEN, delay=1)
        click_at(RIGHT_SETTING, delay=3)
        click_at(RIGHT_CONCEDE1, delay=3)
        click_at(RIGHT_CONCEDE2, delay=3)
        click_at(LEFT_SCREEN, delay=1)
        click_at(LEFT_RETURN, delay=3)

    # 返回按钮顺序也可以随机，或者按固定顺序
    #if random.choice([True, False]):
    #    click_at(RIGHT_RETURN, delay=3)
    #    click_at(LEFT_RETURN, delay=3)
    #else:
    #    click_at(LEFT_RETURN, delay=3)
     #   click_at(RIGHT_RETURN, delay=3)


# -------------------------------
# 左右屏坐标配置
# -------------------------------
# 左屏
LEFT_PLAY_BUTTON = (1288, 659)
LEFT_HAND_CONFIRM = (1277, 640)
LEFT_PASS = (1831, 346)
LEFT_SETTING = (668, 687)
LEFT_CONCEDE1 = (1274, 387)
LEFT_CONCEDE2 = (1382, 388)
LEFT_RETURN = (785, 645)
LEFT_SCREEN = (1843, 443)

# 右屏
RIGHT_PLAY_BUTTON = (644, 656)
RIGHT_HAND_CONFIRM = (636, 643)
RIGHT_PASS = (1189, 345)
RIGHT_SETTING = (27, 687)
RIGHT_CONCEDE1 = (641, 389)
RIGHT_CONCEDE2 = (745, 388)
RIGHT_RETURN = (785, 645)
RIGHT_SCREEN = (100, 390)

# -------------------------------
# 点击函数
# -------------------------------
def click_at(coord, delay=0.5):
    """点击指定坐标一次，带随机偏移"""
    pyautogui.moveTo(coord[0], coord[1], duration=0.2)
    offset_x = int((0.5 - random.random()) * 6)
    offset_y = int((0.5 - random.random()) * 6)
    pyautogui.click(coord[0] + offset_x, coord[1] + offset_y)
    print(f"点击 at ({coord[0]+offset_x}, {coord[1]+offset_y})")
    time.sleep(delay)

# -------------------------------
# 单局流程
# -------------------------------
def play_one_round(pass_times=0):
    # 点击 Play
    click_at(LEFT_SCREEN)
    click_at(LEFT_PLAY_BUTTON)
    click_at(RIGHT_SCREEN)
    click_at(RIGHT_PLAY_BUTTON)
    time.sleep(30)  # 等待匹配阶段黑屏结束

    # 点击手牌确认
    click_at(LEFT_SCREEN)
    click_at(LEFT_HAND_CONFIRM)
    click_at(RIGHT_SCREEN)
    click_at(RIGHT_HAND_CONFIRM)
    time.sleep(10)

    # 点击 Pass
    for i in range(pass_times):
        print(f"Pass 第 {i+1} 次")
        click_at(LEFT_SCREEN, delay=1)
        click_at(LEFT_PASS, delay=5)
        click_at(RIGHT_SCREEN, delay=1)
        click_at(RIGHT_PASS, delay=5)
        click_at(LEFT_SCREEN, delay=1)
        click_at(LEFT_PASS, delay=5)
        click_at(RIGHT_SCREEN, delay=1)
        click_at(RIGHT_PASS, delay=5)

    surrender_both_screens()
    time.sleep(30)

# -------------------------------
# 主循环
# -------------------------------
if __name__ == "__main__":
    total_rounds = 9000  # <-- 设置循环次数
    for round_num in range(1, total_rounds+1):
        print(f"\n===== 开始第 {round_num} 局 =====")
        play_one_round(pass_times=15)
        print(f"===== 第 {round_num} 局完成 =====\n")
    print("所有操作完成")

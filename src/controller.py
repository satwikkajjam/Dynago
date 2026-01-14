import pyautogui
import time

pyautogui.FAILSAFE = False

last_action_time = 0
ACTION_DELAY = 1

def can_act():
    global last_action_time
    if time.time() - last_action_time > ACTION_DELAY:
        last_action_time = time.time()
        return True
    return False


def move_cursor(x, y):
    screen_w, screen_h = pyautogui.size()
    pyautogui.moveTo(x * screen_w, y * screen_h, duration=0.05)


def left_click():
    if can_act():
        pyautogui.click()


def scroll(direction):
    if can_act():
        if direction == "up":
            pyautogui.scroll(40)
        else:
            pyautogui.scroll(-40)


def swipe_tab(direction):
    if can_act():
        if direction == "left":
            pyautogui.hotkey("command", "shift", "[")
        else:
            pyautogui.hotkey("command", "shift", "]")

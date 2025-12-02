import keyboard
import pyautogui
from PIL import ImageGrab
x = 1

def screenshot_right_half():
    global x
    screen_width, screen_height = pyautogui.size()
    left = screen_width // 2
    top = 0
    right = screen_width
    bottom = screen_height

    img = ImageGrab.grab(bbox=(left, top, right, bottom))
    img.save(f"C:/Users/kerols/Downloads/opendoors/scrennum{x}.png")
    x += 1
    print("✅ تم حفظ سكرينشوت للنص اليمين.")

keyboard.add_hotkey("\\", screenshot_right_half)

print("⏳ اضغط على زر \\ لأخذ سكرينشوت للنص اليمين.")
keyboard.wait()

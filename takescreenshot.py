import pyscreenshot as ImageGrab

# ناخد أبعاد الشاشة كلها
screen = ImageGrab.grab()
width, height = screen.size

# نحدد نص الشاشة اليمين
right_half = (width // 2, 0, width, height)

# ناخد سكرين شوت للنص اليمين
img = ImageGrab.grab(bbox=right_half)

num=1
path=R"C:\Users\kerols\Downloads\quiz2"
numpng=F"\png{num}.png"
img.save(F"{path+numpng}")

import serial
import time

# افتح الاتصال مع ESP32
ser = serial.Serial('COM5', 115200, timeout=1)
time.sleep(2)  # استنى ثانيتين لحد ما ESP32 يجهز

print("Waiting for ESP32 messages...\n")
num=-1
while True:
    if ser.in_waiting > 0:
        message = ser.readline().decode(errors='ignore').strip()
        if message.lower() == "hello world":
                
                screen = ImageGrab.grab()
                width, height = screen.size

                # نحدد نص الشاشة اليمين
                right_half = (width // 2, 0, width, height)

                # ناخد سكرين شوت للنص اليمين
                img = ImageGrab.grab(bbox=right_half)

                
                path=R"C:\Users\kerols\Downloads\quiz2"
                num +=1
                numpng=F"\png{num}.png"
                img.save(F"{path+numpng}")
                print(num)



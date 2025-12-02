import pygame

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("⚠️ No joystick/gamepad detected!")
    exit()

js = pygame.joystick.Joystick(0)
js.init()
print("✅ Detected:", js.get_name())
print("Buttons:", js.get_numbuttons(), "Axes:", js.get_numaxes(), "Hats:", js.get_numhats())

while True:
    for event in pygame.event.get():
        print(event)

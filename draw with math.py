from math import sin, cos
import turtle
import keyboard
import time

d = turtle.Turtle()
screen = d.getscreen()
d.speed(0)
x = 0

while True:
    y = 100 * sin(x / 10)
    d.goto(x - 200, y)
    x += 1
    time.sleep(0.01)
    if x == 400:
        d.goto(0,0)
    if keyboard.is_pressed("y"):
        break

turtle.done()

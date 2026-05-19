import mouse
import keyboard
import os
import time

print("The recording will be start soon take your seat and ready to fly")
events = mouse.record(button='left', target_types=('up','down'))
keyboard.wait('esc')

print("Replay will play for 100 seconds")
start = time.time()
while time.time() - start < 100:
    mouse.play(events)


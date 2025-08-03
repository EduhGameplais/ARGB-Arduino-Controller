from controller import ARGBFanController
import mss
import numpy as np
from PIL import Image

def get_average_screen_color():
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        screenshot = sct.grab(monitor)

        img = np.array(screenshot)

        rgb = img[:, :, :3]

        avg_color = np.mean(rgb.reshape(-1, 3), axis=0)

        r, g, b = map(int, avg_color)
        return r, g, b

#print("Cor colora cor cor:", get_average_screen_color())

def update(fan: ARGBFanController):
    fan.set_all_leds(get_average_screen_color())
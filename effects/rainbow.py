from random import randint
from controller import ARGBFanController

step_rate = 2

def lerp_color(c1, c2, step):
    if c1 < c2:
        return min(c1 + step, c2)
    elif c1 > c2:
        return max(c1 - step, c2)
    else:
        return c1

r, g, b = 0, 0, 0

target_r, target_g, target_b = 255, 0, 0

targets = [
    [255,0,0],
    [0,255,0],
    [0,0,255]
]

def calculate_rgb():
    global r, g, b
    global target_r, target_g, target_b
    
    r = lerp_color(r, target_r, step_rate)
    g = lerp_color(g, target_g, step_rate)
    b = lerp_color(b, target_b, step_rate)

    if (r, g, b) == (target_r, target_g, target_b):
        
        next_target_index = targets.index([target_r, target_g, target_b]) + 1
        
        if next_target_index > len(targets)-1:
            next_target_index = 0
        
        target_r = targets[next_target_index][0]
        target_g = targets[next_target_index][1]
        target_b = targets[next_target_index][2]

def smooth(fan: ARGBFanController):
    calculate_rgb()
    
    fan.set_all_leds(r,g,b)

def default(fan: ARGBFanController):
    calculate_rgb()
    
    fan.set_rgb_to_led(randint(0,11),r,g,b)

actual_led = 0

steps_to_new_led = 10
steps = 0

def circular(fan: ARGBFanController):
    calculate_rgb()
    
    global actual_led, steps_to_new_led, steps
    
    steps+=1
    
    if steps > steps_to_new_led:
        actual_led += 1
        steps = 0
    
    if actual_led > 10:
        actual_led = 0
    
    fan.set_rgb_to_led(actual_led,r,g,b)
    
    led_to_clear = (actual_led - 3) % 11
    fan.set_rgb_to_led(led_to_clear, 0, 0, 0)

    
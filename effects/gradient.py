from random import randint
from controller import ARGBFanController

gradient_colours = [[255,0,255], [0,255,0]]

r, g, b = 0, 0, 0

target_r, target_g, target_b = 255, 0, 255

def lerp_color(c1, c2, step):
    if c1 < c2:
        return min(c1 + step, c2)
    elif c1 > c2:
        return max(c1 - step, c2)
    else:
        return c1

def lerp(target: list[list[int]], step_rate: int):
    global gradient_colours
    global r, g, b
    global target_r, target_g, target_b
    
    if target != gradient_colours:
        gradient_colours = target
        target_r, target_g, target_b = gradient_colours[0][0], gradient_colours[0][1], gradient_colours[0][2]
    
    r = lerp_color(r, target_r, step_rate)
    g = lerp_color(g, target_g, step_rate)
    b = lerp_color(b, target_b, step_rate)
        
    if (r, g, b) == (target_r, target_g, target_b):
        
        next_target_index = gradient_colours.index([target_r, target_g, target_b]) + 1
        
        if next_target_index > len(gradient_colours)-1:
            next_target_index = 0
        
        target_r = gradient_colours[next_target_index][0]
        target_g = gradient_colours[next_target_index][1]
        target_b = gradient_colours[next_target_index][2]
    
def default(fan: ARGBFanController, target, step_rate: int):
    lerp(target, step_rate)
    fan.set_rgb_to_led(randint(0,11),r,g,b)
    
def smooth(fan: ARGBFanController, target, step_rate: int):
    lerp(target, step_rate)
    fan.set_all_leds(r,g,b)
import threading
import time
from flask import Flask, render_template, request
from controller import ARGBFanController
import json

from effects import audio, gradient, rainbow, screen

app = Flask(__name__)

modes = ["static", "rainbow", "rainbow smooth", "gradient", "gradient smooth"]


actual_mode = "static"

circular_speed = 0

gradient_colours = [[255,0,255], [0,255,0]]

fan = ARGBFanController()

@app.route('/')
def home():
    return render_template('index.html')

@app.get("/set_leds_colour/<int:r>/<int:g>/<int:b>")
def set_leds_colour(r,g,b): #only in static mode
    fan.set_all_leds(r,g,b)
    return "colour_set"

@app.get("/set_led_colour/<int:led_id>/<int:r>/<int:g>/<int:b>")
def set_led_colour(led_id,r,g,b): #only in static mode
    fan.set_rgb_to_led(led_id,r,g,b)
    return "colour_set"

@app.post("/set_gradient_colours")
def set_gradient_colours():
    global gradient_colours
    try:
        data = request.get_json()
        if not isinstance(data, list) or not all(isinstance(c, list) and len(c) == 3 for c in data):
            return "invalid_format", 400
        gradient_colours = data
        return "gradient_colours_set"
    except Exception as e:
        return f"error: {str(e)}", 500

@app.post("/set_circular_speed/<int:speed>")
def set_circular_speed(speed):
    global circular_speed
    circular_speed = speed

@app.get("/modes")
def get_modes():
    return json.dumps(modes)

def modes_loop():
    while True:
        time.sleep(0.01) #100hz
        
        match actual_mode:
            case "rainbow":
                rainbow.default(fan)
            case "rainbow smooth":
                rainbow.smooth(fan)
            case "rainbow circular":
                rainbow.circular(fan)
            case "gradient":
                gradient.default(fan, gradient_colours, 2)
            case "gradient smooth":
                gradient.smooth(fan, gradient_colours, 2)
            case "screen":
                screen.update(fan)
            case "microfone":
                audio.microfone(fan,255,255,255)
            case "audio pc":
                audio.audio(fan)
            

threading.Thread(target=modes_loop).start()

@app.post("/set_mode/<mode>")
def set_mode(mode):
    global actual_mode
    actual_mode = mode
    return "ok"
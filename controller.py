import time
import serial

class ARGBFanController:
    def __init__(self, led_count = 11, port = "/dev/ttyUSB0", baudrate = 115200):
        self.led_count = led_count
        self.port = port
        self.arduino = serial.Serial(port, baudrate)
        self.arduino.dtr = False
        time.sleep(3)
        self.set_all_leds(0,0,0)
        time.sleep(0.01)
        self.set_all_leds(0,0,0)
        
    def set_rgb_to_led(self, led_id, r, g, b):
        data = [0xAA, 0x01, led_id, r, g, b, 0xFF]
        self.arduino.write(bytes(data))
        
    def set_all_leds(self, r, g, b):
        self.arduino.write(bytes([0xAA, 0x02, r,g,b, 0xFF]))



#include <FastLED.h>

#define NUM_LEDS 11
#define DATA_PIN 6

CRGB leds[NUM_LEDS];

enum State {
  WAIT_START,
  WAIT_COMMAND,
  WAIT_DATA,
  WAIT_END
};

State state = WAIT_START;
byte buffer[8];
int index = 0;
byte command = 0;

bool connected_anim = false;
unsigned long lastByteTime = 0;
const unsigned long TIMEOUT_MS = 100;

void fadeTrail(int colorR, int colorG, int colorB) {
  for (int i = 0; i < NUM_LEDS + 4; i++) {
    for (int c = 0; c <= 255; c += 8) {
      if (i - 3 >= 0 && i - 3 < NUM_LEDS)
        leds[i - 3] = CRGB::Black;

      if (i - 1 >= 0 && i - 1 < NUM_LEDS)
        leds[i - 1] = CRGB(colorR, colorG, colorB);

      if (i >= 0 && i < NUM_LEDS)
        leds[i] = CRGB(c, c, c);

      FastLED.show();
      delay(2);
    }
  }
}

void setup() {
  Serial.begin(115200);
  FastLED.addLeds<WS2811, DATA_PIN, GRB>(leds, NUM_LEDS).setCorrection(TypicalLEDStrip);
  FastLED.clear(true);
}

void loop() {
  while (Serial.available()) {
    byte b = Serial.read();
    lastByteTime = millis();

    if (!connected_anim) {
      connected_anim = true;
      fadeTrail(120, 200, 45);
    }

    switch (state) {
      case WAIT_START:
        if (b == 0xAA) {
          index = 0;
          state = WAIT_COMMAND;
        }
        break;

      case WAIT_COMMAND:
        command = b;
        index = 0;
        state = WAIT_DATA;
        break;

      case WAIT_DATA:
        buffer[index++] = b;

        if ((command == 0x01 && index >= 4) || (command == 0x02 && index >= 3)) {
          state = WAIT_END;
        }
        break;

      case WAIT_END:
        if (b == 0xFF) {
          if (command == 0x01 && index == 4) {
            int led = buffer[0];
            int r = buffer[1];
            int g = buffer[2];
            int b = buffer[3];
            if (led >= 0 && led < NUM_LEDS) {
              leds[led] = CRGB(r, g, b);
              FastLED.show();
            }
          } else if (command == 0x02 && index == 3) {
            int r = buffer[0];
            int g = buffer[1];
            int b = buffer[2];
            for (int i = 0; i < NUM_LEDS; i++) {
              leds[i] = CRGB(r, g, b);
            }
            FastLED.show();
          }
        }
        state = WAIT_START;
        break;
    }
  }

  // Reset por timeout de comunicação incompleta
  if (millis() - lastByteTime > TIMEOUT_MS && state != WAIT_START) {
    state = WAIT_START;
    index = 0;
  }
}

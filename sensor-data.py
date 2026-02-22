import RPi.GPIO as GPIO
import time

LINE_PIN = 6  # Your Grove Digital Port (GPIO 6)

GPIO.setmode(GPIO.BCM)
GPIO.setup(LINE_PIN, GPIO.IN)

try:
    while True:
        # 1 = Black line detected (or no reflection)
        # 0 = White surface detected (reflection)
        if GPIO.input(LINE_PIN):
            print("Black Line Detected")
        else:
            print("White Surface")
        
        time.sleep(0.1)

except KeyboardInterrupt:
    GPIO.cleanup()

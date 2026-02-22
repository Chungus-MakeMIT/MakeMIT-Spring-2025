import RPi.GPIO as GPIO
import time

SIG_PIN = 23  # GPIO pin

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

def measure_distance():
    # Trigger pulse
    GPIO.setup(SIG_PIN, GPIO.OUT)
    GPIO.output(SIG_PIN, GPIO.LOW)
    time.sleep(0.000002)
    GPIO.output(SIG_PIN, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(SIG_PIN, GPIO.LOW)

    # Switch to input
    GPIO.setup(SIG_PIN, GPIO.IN)

    # Wait for rising edge
    start_time = time.time()
    timeout = start_time + 0.02
    while GPIO.input(SIG_PIN) == 0:
        if time.time() > timeout:
            return None
        start_time = time.time()

    # Wait for falling edge
    end_time = time.time()
    timeout = end_time + 0.02
    while GPIO.input(SIG_PIN) == 1:
        if time.time() > timeout:
            return None
        end_time = time.time()

    duration = end_time - start_time
    distance = duration * 17150  # cm

    return round(distance, 2)

try:
    while True:
        d = measure_distance()
        if d is not None:
            print(f"Distance: {d} cm")
        else:
            print("Timeout")
        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()
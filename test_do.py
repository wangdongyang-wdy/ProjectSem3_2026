import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BCM)
DO = 17
GPIO.setup(DO,GPIO.IN)
while True:
 print("DO =",GPIO.input(DO))
 time.sleep(1)

import RPi.GPIO as GPIO
import time
from datetime import datetime
GPIO.setmode(GPIO.BCM)
DO = 17
GPIO.setup(DO,GPIO.IN)
with open("real_do.csv","a") as f:
 while True:
  value =GPIO.input(DO)
  now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
  line = f"{now},{value}"
  print(line)
  f.write(line + "\n")
  f.flush()
  time.sleep(30)

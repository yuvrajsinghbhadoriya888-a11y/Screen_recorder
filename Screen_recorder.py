import cv2
import pyautogui
import numpy as np
from win32api import GetSystemMetrics
import time

width = GetSystemMetrics(0)
height = GetSystemMetrics(1)
dim = (width, height)

f = cv2.VideoWriter_fourcc(*"XVID")
output = cv2.VideoWriter("SC1.avi", f, 10.0, dim)

start_time = time.time()
duration = 10
end_time = start_time + duration 

while True:
	# capture the screen
	img = pyautogui.screenshot()
	frame = np.array(img)
	# convert RGB to BGR for OpenCV
	frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

	# write the frame
	output.write(frame)

	# optional: display (can be commented out if not needed)
	cv2.imshow('Screen Recorder', frame)

	# stop after duration
	if time.time() > end_time:
		break

	# allow exit on 'q'
	if cv2.waitKey(1) & 0xFF == ord('q'):
		break

# cleanup
output.release()
cv2.destroyAllWindows()


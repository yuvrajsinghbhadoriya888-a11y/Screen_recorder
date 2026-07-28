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
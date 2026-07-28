import cv2
import pyautogui
import numpy as np
from win32api import GetSystemMetrics
import time

width = GetSystemMetrics(0)
height = GetSystemMetrics(1)
dim = (width, height)

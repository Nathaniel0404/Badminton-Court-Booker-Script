import webbrowser
import datetime
import time
import pyautogui

while True:
    if datetime.datetime.now().minute == 0:
        webbrowser.open('https://universityofbristol.legendonlineservices.co.uk/enterprise/bookingscentre/index')
        break
    
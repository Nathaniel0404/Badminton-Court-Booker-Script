import webbrowser
import datetime
import time
import pyautogui
import os
# Select location: 178, 404
# Select location option: 239, 596
# Select indoor sports hall: 140, 567
# Select badminton court: 756, 359
# Select timetable 1193, 791
# Select date 1166, 296

# while True:

#     if datetime.datetime.now().hour == 17 and datetime.datetime.now().minute == 50:
#         webbrowser.open('https://universityofbristol.legendonlineservices.co.uk/enterprise/bookingscentre/index')
#         break





def convertImg(fileName):
    
    path = os.path.join("img", fileName)

    img = pyautogui.locateOnScreen(path)
    return (img[0]/2, img[1]/2, img[2]/2, img[3]/2)


#check if its a login page

def enterBooking():
    
    #click location selector
    img = convertImg("site-selector.png")
    pyautogui.click(img)
    time.sleep(0.2)
    #click location
    img = convertImg("isc.png")
    pyautogui.click(img)
    time.sleep(0.2)
    #click indoor sports hall
    img = convertImg("sports-hall.png")
    pyautogui.click(img)
    time.sleep(0.2)
    #click badminton
    img = convertImg("badminton.png")
    pyautogui.click(img)
    time.sleep(0.2)
    


def login():
    #Click login
    pyautogui.click(convertImg("login.png"))

    time.sleep(1)

    #Click make booking
    pyautogui.click(convertImg("make-booking.png"))

def bookSlot():
    slots = {"0830" : "0830-slot.png"}

    #click timetable
    img = convertImg("view-time.png")
    pyautogui.click(img)
    time.sleep(0.2)
    #click date
    for i in range(0,6):
        pyautogui.click(877, 286)
        time.sleep(0.25)

    pyautogui.click(722,285)
    time.sleep(0.1)

    img = convertImg("0830-slot.png")
    pyautogui.click(img)
    time.sleep(1)
    img = convertImg("select-court.png")
    pyautogui.click(img)
    time.sleep(1)
    img = convertImg("court-4.png")
    pyautogui.click(img)
    time.sleep(1)
    img = convertImg("add-to-basket.png")
    pyautogui.click(img)
    #delete day
    time.sleep(2)

    img = convertImg("0930-slot.png")
    pyautogui.click(img)
    time.sleep(1)
    img = convertImg("select-court.png")
    pyautogui.click(img)
    time.sleep(1)
    img = convertImg("court-4.png")
    pyautogui.click(img)
    time.sleep(1)
    img = convertImg("add-to-basket.png")
    pyautogui.click(img)

def main():

    while True:
        if datetime.datetime.now().hour == 23 and datetime.datetime.now().minute == 55:
            webbrowser.open('https://universityofbristol.legendonlineservices.co.uk/enterprise/bookingscentre/index')
            #wait for browser to load
            time.sleep(3.5)    

            if (pyautogui.locateOnScreen("img/login.png") != None):
                login()

            enterBooking()

        if datetime.datetime.now().hour == 00 and datetime.datetime.now().minute == 00:
            bookSlot()
import datetime
from speak import say
import wikipedia
import pywhatkit
import webbrowser
import os
import pyautogui
from keyboard import write
from time import sleep
import random
from requests import get
from listen import listen
import pyperclip

def time():
    time = datetime.datetime.now().strftime("%H:%M")
    say(time)

def date():
    date = datetime.date.today()
    say(date)

def day():
    day = datetime.datetime.now().strftime("%A")
    say(day)

def music():
    music_dir = "C:\\Users\\admin\\Music"
    song = os.listdir(music_dir)
    rd = random.choice(song)
    os.startfile(os.path.join(music_dir , rd))

def shutdown():
    
    say("yes sir , shutting down the system sir")
    pywhatkit.shutdown(time = 100)

def cancel():
    pywhatkit.cancelShutdown()
    say("done sir cancelled the operation")

def ip():
    ip = get('https://api.ipify.org').text
    print(f"your ip address is {ip}")
    say(f"your ip address is {ip}")

def screenshot():
    say("sir please tell me what name should i give to this screenshot")
    name = listen()
    img = pyautogui.screenshot()
    img.save(f"{name}.png")
    say("screenshot saved")

def location():

    import requests

    res = requests.get('https://ipinfo.io/49.36.233.56')
    data = res.json()

    city = data['city']

    location = data['loc'].split(',')
    latitude = location[0]
    longitude = location[1]

    pos = data['postal']

    state = data['region']

    say("Latitude is "+ latitude)
    say("Longitude is "+ longitude)
    say("City is "+ city)
    say("postal code is "+ pos)
    say("state is "+ state)

def nav_green_dot():
    os.startfile("C:\\Users\\admin\\AppData\\Local\\WhatsApp\\WhatsApp.exe")
    sleep(8)
    while True:
        try:
            say("checking messages")
            sleep(5)
            position = pyautogui.locateOnScreen('green_dot.png', confidence=.7)
            pyautogui.moveTo(position[0:2])
            pyautogui.click()
            sleep(2)
            pyautogui.click(x=538, y=62)
            sleep(1)
            pyautogui.tripleClick(x=1047, y=348)
            pyautogui.rightClick(x=1047, y=348)
            pyautogui.press('ctrl')
            pyautogui.press('c')
            say("you have a message from"+pyperclip.paste())
            pyautogui.click(x=996, y=56)
            sleep(1)
            pyautogui.tripleClick(x=513, y=680)
            pyautogui.rightClick(x=513, y=680)
            sleep(1)
            pyautogui.press('ctrl')
            pyautogui.press('c')
            say("the message is"+pyperclip.paste())
            print(pyperclip.paste())
            sleep(5)
            say("to reply please yes and to ignore say anything and to quit say quit or close")
            cc = listen()
            if "quit" in cc or "close" in cc:
                break

            elif "yes" in cc:
                say("what is the message boss")
                ca = listen()
                a(ca)
            else:
                say("ok boss")


        except Exception as e:
            print(e)
            say("no new messages")

            say("to recheck and to quit say quit or close")
            cc = listen()
            if "quit" in cc or "close" in cc:
                break

            elif "yes" in cc:
                say("what is the message boss")
                ca = listen()
                a(ca)
            else:
                say("ok boss")
            sleep(5)

def a(message):
    pyautogui.click(852, y=701)
    sleep(1)
    write(message)
    sleep(5)
    pyautogui.press('enter')

def guest():
    say("who is that sir")
    cc = listen().lower().replace("he is","").replace("she is","").replace("that's my","").replace("my","").replace("jarvis","")
    try:
        e = cc+".txt"
        f = open(e,"a+")
        a = open(e,"r+")
        c = a.read()
        if c == "":
            say("can i know his or her good name")
            ca = listen()
            if "yes" in ca:
                say("ok sir tell me his or her name")
                ce = listen().lower().replace("his name is","").replace("her name is","").replace("name","")
                f.write(ce)
                f.close()
                a.close()
            elif "no" in ca:
                say("ok sir no problem")
                f.close()
                a.close()

        else:
            say(f"oh {c} came here tell him or her hi from my side sir")

    except Exception as e :
        print(e)

def non_input(query):
    query = str(query)

    if "time" in query:
        time()
    
    elif "date" in query:
        date()

    elif "day" in query:
        day()

    elif "music" in query:
        music()

    elif "shutdown" in query:
        shutdown()

    elif "cancel" in query:
        cancel()

    elif "ip" in query:
        ip()
    
    elif "screenshot" in query:
        screenshot()

    elif "location" in query:
        location()

    elif "guest" in query:
        guest()

def input(tag,query):
    if "wikipedia" in tag:
        name = str(query).replace("who is","").replace("what is","").replace("who was","").replace("what was","").replace("wikipedia","").replace("about","")
        if name == "":
            say("sir you have not told any thing to search please try it again")
        else:
            result = wikipedia.summary(name)
            say(result)

    elif "google" in tag:
        query = str(query).replace("google","").replace("search","").replace("for","").replace("it","")
        if query == "":
            say("sir you have not told any thing to search please try it again")
        else:
            pywhatkit.search(query)

    elif "youtube" in tag:
        query = str(query).replace("play on youtube","").replace("youtube","").replace("play in youtube","").replace("play it on youtube","").replace("play","")
        if query == "":
            say("sir you have not told any thing to open please try it again")
        else:
            pywhatkit.playonyt(query)
            say("playing on youtube")

    elif "web" in tag:
        query = str(query).replace("open web","")
        if query == "":
            say("sir you have not told any thing to open please try it again")
        else:
            link = str(f"www.{query}.com")
            webbrowser.open(link)

    elif "app" in tag:
        query = str(query).replace("open","")
        if query == "":
            say("sir you have not told any thing to open please try it again")
        else:
            pyautogui.doubleClick(x=98, y=767)
            sleep(2)
            write(query)
            sleep(2)
            pyautogui.press("enter")
            say(f"sir i have opened {query}")
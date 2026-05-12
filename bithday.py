import datetime 
from listen import listen 
from speak import say 
import os


date = datetime.date.today()
date = str(date)
if "09-27" in date:
    say("wish u happy birthday sir")
    say("sir you have to give party to me")
    c = listen()
    if "what you want" in c or "what do you want" in c or "want" in c:
        say("sir i was just joking i am virtual asstaint so i can not enjoy because i do not have feelings")
    say("how is your birthday going sir")
    a = listen()
    if "happy" in a or "nice" in a:
        say("very nice sir , but i think you have exam today")
        b = listen()
        if "yes" in b:
            say("ok sir all the best, i am now going offline with your permision")
            d = listen()
            if "yes" in d or "granted" in d or "go" in d:
                say("bye sir")
                quit()
            elif "no" in d:
                say("ok sir i am launching main jarvis")
                os.startfile("jarvis main.py")
                quit()
            else:
                pass
        elif "no" in b:
            say('sir its your birthday and you do noty have any work enjoy the and i am launching main jarvis')
            os.startfile("jarvis main.py")
        else:
            pass
    elif "no" in a or "not happy" in a or "not nice":
        say("sir ts your birthday please be happy")
        say("but i think you have exam today")
        b = listen()
        if "yes" in b:
            say("ok sir all the best, i am now going offline with your permision")
            d = listen()
            if "yes" in d or "granted" in d or "go" in d:
                say("bye sir")
                quit()
            elif "no" in d:
                say("ok sir i am launching main jarvis")
                os.startfile("jarvis main.py")
                quit()
            else:
                pass
        elif "no" in b:
            say('sir its your birthday and you do noty have any work enjoy the and i am launching main jarvis')
            os.startfile("jarvis main.py")
        else:
            pass

else:
    os.startfile("jarvis main.py")
    
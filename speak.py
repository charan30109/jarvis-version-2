import pyttsx3



def say(text):
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty("voices")
    engine.setProperty('voice',voices[1].id)
    engine.setProperty('rate',140)
    print("     ")
    print(f"jarvis : {text}")
    engine.say(text=text)
    engine.runAndWait()
    print("     ")


import pyttsx3
import time

while True:

    engine = pyttsx3.init("sapi5")

    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)

    engine.say("Traffic alert")

    engine.runAndWait()

    del engine

    print("Spoken")

    time.sleep(5)
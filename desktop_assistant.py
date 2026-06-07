import speech_recognition as sr
import os

r = sr.Recognizer()

print("Assistant Started")

while True:

    with sr.Microphone() as source:

        print("Listening...")

        audio = r.listen(source)

        try:

            text = r.recognize_google(audio).lower()

            print("You:", text)

            if "open notepad" in text:

                os.system("notepad")

            elif "open calculator" in text:

                os.system("calc")

            elif "bye" in text:

                print("Goodbye")

                break

            else:

                print("Command not found")

        except:

            print("Try again")
import speech_recognition as sr
import webbrowser

r = sr.Recognizer()

print("Super Assistant Started")

while True:

    with sr.Microphone() as source:

        print("Listening...")

        audio = r.listen(source)

        try:

            text = r.recognize_google(audio).lower()

            print("You:", text)

            if "open youtube" in text:

                webbrowser.open("https://youtube.com")

            elif "open google" in text:

                webbrowser.open("https://google.com")

            elif "open chatgpt" in text:

                webbrowser.open("https://chatgpt.com")

            elif "bye" in text:

                print("Goodbye")

                break

            else:

                print("Unknown command")

        except:

            print("Please repeat")
import speech_recognition as sr
import pyttsx3
import google.generativeai as genai

API_KEY = "YOUR_API_KEY"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

chat = model.start_chat(history=[])

engine = pyttsx3.init()

recognizer = sr.Recognizer()

def speak(text):

    print("\nBot:", text)

    engine.say(text)

    engine.runAndWait()

print("Jarvis Started")

while True:

    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(source, duration=1)

        print("\nListening...")

        audio = recognizer.listen(source)

        try:

            text = recognizer.recognize_google(audio)

            print("You:", text)

            if text.lower() == "bye":

                speak("Goodbye")

                break

            response = chat.send_message(text)

            speak(response.text)

        except Exception:

            print("Could not understand")
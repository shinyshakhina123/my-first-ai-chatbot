import datetime
import google.generativeai as genai
import os
import webbrowser

API_KEY ="YOUR_API_KEY"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

chat = model.start_chat(history=[])

print("Assistant Started")

while True:

    msg = input("You: ")

    if msg.lower() == "bye":
        break

    elif "open youtube" in msg.lower():

        webbrowser.open("https://youtube.com")

    elif "open google" in msg.lower():

        webbrowser.open("https://google.com")

    elif "open notepad" in msg.lower():
        os.system("notepad")
    elif "time" in msg.lower():
        now = datetime.datetime.now()
        print("Bot:", now.strftime("%H:%M:%S"))
    elif "date" in msg.lower():
        today = datetime.date.today()
        print("Bot:", today.strftime("%Y-%m-%d"))
    elif "calculate" in msg.lower():
        expression = msg.lower().replace("calculate", "", 1).strip()
        try:
            result = eval(expression)
            print("Bot:", result)
        except Exception:
            print("Bot: Invalid calculation")
        continue

    try:
        response = chat.send_message(msg)
        print("Bot:", response.text)
    except Exception as e:
        print("Bot: AI unavailable or API problem")
        print(e)
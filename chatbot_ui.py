import tkinter as tk
from tkinter import scrolledtext
import google.generativeai as genai

API_KEY = "AIzaSyAKsRl2rsYwk3sxFndkegpiMF4WOlcbdU0" 

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

chat = model.start_chat(history=[])

def send():

    msg = entry.get()

    if msg == "":
        return

    chatbox.insert(
        tk.END,
        "\nYou: " + msg + "\n",
        "user"
    )

    entry.delete(0, tk.END)

    try:

        response = chat.send_message(msg)

        chatbox.insert(
            tk.END,
            "Bot: " + response.text + "\n",
            "bot"
        )

    except Exception as e:

        chatbox.insert(
            tk.END,
            "Bot: Error\n",
            "bot"
        )

    chatbox.see(tk.END)

window = tk.Tk()

window.title("Shiny AI Assistant")

window.geometry("700x800")

window.configure(bg="#121212")

chatbox = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    bg="#1e1e1e",
    fg="white",
    insertbackground="white",
    font=("Arial",12),
    borderwidth=0
)

chatbox.tag_config(
    "user",
    foreground="#00ff99",
    font=("Arial",12,"bold")
)

chatbox.tag_config(
    "bot",
    foreground="#ffffff",
    font=("Arial",12)
)

chatbox.pack(
    padx=15,
    pady=15,
    fill="both",
    expand=True
)

entry = tk.Entry(
    window,
    font=("Arial",14),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white",
    borderwidth=0
)

entry.pack(
    fill="x",
    padx=15,
    pady=10
)


entry.bind("<Return>", lambda event: send())

button = tk.Button(
    window,
    text="Send",
    command=send,
    font=("Arial", 12),
    bg="#2b2b2b",
    fg="white",
    activebackground="#3a3a3a",
    activeforeground="white",
    borderwidth=0
)

button.pack(
    pady=10
)

window.mainloop()
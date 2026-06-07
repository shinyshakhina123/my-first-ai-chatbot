import tkinter as tk

def send():
    msg = entry.get().lower()

    chat.insert(tk.END, "You: " + msg + "\n")

    if msg == "hi":
        reply = "Hello!"
    elif msg == "how are you":
        reply = "I am fine!"
    elif msg == "what is your name":
        reply = "I am a chatbot!"
    elif msg == "bye":
        reply = "Goodbye!"
    else:
        reply = "I don't understand"

    chat.insert(tk.END, "Bot: " + reply + "\n")

    entry.delete(0, tk.END)

window = tk.Tk()
window.title("My AI Chatbot")
window.geometry("400x500")

chat = tk.Text(window)
chat.pack()

entry = tk.Entry(window, width=40)
entry.pack()

button = tk.Button(window, text="Send", command=send)
button.pack()

window.mainloop()
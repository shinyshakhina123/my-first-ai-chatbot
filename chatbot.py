while True:
    msg = input("You: ").lower()

    if msg == "hi":
        print("Bot: Hello!")

    elif msg == "how are you":
        print("Bot: I am fine!")

    elif msg == "what is your name":
        print("Bot: I am a chatbot!")

    elif msg == "bye":
        print("Bot: Bye!")
        break

    else:
        print("Bot: I don't understand")
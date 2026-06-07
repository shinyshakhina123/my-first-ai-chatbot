memory = []

while True:
    msg = input("You: ")

    memory.append(msg)

    text = msg.lower()

    if "hi" in text:
        print("Bot: Hello!")

    elif "my name is" in text:
        name = text.replace("my name is","")
        print("Bot: Nice to meet you", name)

    elif "what did i say" in text:
        print("Bot: You previously said:")
        for m in memory:
            print("-", m)

    elif "bye" in text:
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Interesting...")
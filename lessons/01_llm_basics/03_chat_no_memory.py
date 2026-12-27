import ollama

MODEL = "llama3.2:3b"

def ask_model(user_text):
    reply = ollama.chat(
        model = MODEL,
        messages = [{"role": "user", "content": user_text}]
    )
    return reply.message.content

def main():
    print("Chatbot is ready! type 'quit' to stop")
    while True:
        user_text = input("\nYou: ").strip()
        if user_text.lower() == 'quit':
            print("Bye!")
            break
        if user_text == "":
            continue
        print("\nBot: ", ask_model(user_text))

if __name__ == "__main__":
    main()        


from src.chatbot import Chatbot


def main():
    bot = Chatbot()
    print("PropertyLoop Chatbot (type 'exit' or 'quit' to stop)")
    while True:
        q = input("You: ").strip()
        if q.lower() in ("exit", "quit"):
            print("Goodbye")
            break
        resp = bot.answer(q)
        print(resp)


if __name__ == "__main__":
    main()

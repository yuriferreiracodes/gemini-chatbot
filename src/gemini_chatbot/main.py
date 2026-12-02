from pprint import pprint

from google import genai

client = genai.Client()  # reads GEMINI_API_KEY from env (.env)

def ask_gemini(prompt: str) -> str:
    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
    )
    return interaction.output_text


def main() -> None:
    # Memory: a list where each message is one item.
    # We send all the messages to Gemini on every question.
    history: list[str] = []
    while True:
        user_input = input("Ask something or type exit to finish the chat: ")
        if user_input.strip().lower() == "exit":
            print("Bye!")
            break
        history.append(f"User: {user_input}")
        answer = ask_gemini("\n".join(history))
        history.append(f"Assistant: {answer}")
        pprint(answer)


if __name__ == "__main__":
    main()

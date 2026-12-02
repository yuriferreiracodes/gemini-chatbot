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
    # Simple memory: the whole conversation is kept in one string
    # and sent to Gemini on every question.
    history = ""
    while True:
        user_input = input("Ask something or type exit to finish the chat: ")
        if user_input.strip().lower() == "exit":
            print("Bye!")
            break
        history += f"User: {user_input}\n"
        answer = ask_gemini(history)
        history += f"Assistant: {answer}\n"
        pprint(answer)


if __name__ == "__main__":
    main()

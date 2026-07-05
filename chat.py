import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer clearly and accurately.
"""

history = []


def chat(user_message: str) -> str:
    history.append(f"User: {user_message}")

    prompt = f"""{SYSTEM_PROMPT}

Conversation:
{chr(10).join(history)}

Assistant:
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    answer = response.text

    history.append(f"Assistant: {answer}")

    return answer


def main():
    print("Chat started. Type 'exit' to quit.\n")

    while True:
        user = input("You : ")

        if user.lower() in ["exit", "quit"]:
            break

        try:
            reply = chat(user)
            print(f"Bot : {reply}\n")
        except Exception as e:
            print(e)


if __name__ == "__main__":
    main()
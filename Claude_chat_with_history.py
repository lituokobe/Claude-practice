import anthropic
import os

api_key = os.getenv("ATHROPIC_API")

client = anthropic.Anthropic(
    api_key = api_key
)

messages = []

def chat_with_claude(user_input):
    messages.append(
        {
            "role": "user",
            "content": [{"type": "text", "text": user_input}]
        }
    )

    response = client.messages.create(
        model = 'claude-3-haiku-20240307',
        max_tokens = 1024,
        messages = messages)

    mode_reply = response.content[0].text

    messages.append(
        {
            "role": "assistant",
            "content": [{"type": "text", "text": mode_reply}]
        }
    )

    return mode_reply

def main():
    print("Chatting with Claude. Enter 'exit' to close the conversation.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye")
            break
        response = chat_with_claude(user_input)
        print(f"Assistant: {response}")

if __name__ == "__main__":
    main()
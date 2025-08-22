import anthropic
import os

api_key = os.getenv("ATHROPIC_API")

client = anthropic.Anthropic(
    api_key = api_key
)

message = client.messages.create(
    model = 'claude-3-haiku-20240307',
    max_tokens = 1024,
    messages = [
        {
            "role":"user",
            "content":"what is NLP?"
        }
    ]
)

print(message.content[0].text)
import anthropic
import os
import httpx
import base64

api_key = os.getenv("ATHROPIC_API")

img1_url = "https://www.bellanaija.com/wp-content/uploads/2017/10/Ugochi-Ihezue-MBGN-600x600.jpg"
img1_type = "image/jpeg"

# convert image to base64 encoding
img1_data = base64.standard_b64encode(httpx.get(img1_url).content).decode("utf-8")

# print(img1_data)

client = anthropic.Anthropic(
    api_key = api_key
)

# Let Clause describe the image.
message = client.messages.create(
    model = 'claude-3-haiku-20240307',
    max_tokens = 1024,
    messages = [
        {
            "role":"user",
            "content":[
                {
                    "type":"image",
                    "source":{
                        "type": "base64",
                        "media_type": img1_type,
                        "data": img1_data
                    },
                },
                {
                    "type":"text",
                    "text":"Describe this image."
                }
            ]
        }
    ]
)

print(message.content[0].text)
import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(
    api_key = os.environ.get("CLAUDE_API_KEY")
)
def main():

    message = client.messages.create(
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": "Hey, Claude",
            }
        ],
        model="claude-haiku-4-5-20251001"
    )

    print(message.content)


if __name__ == "__main__":
    main()

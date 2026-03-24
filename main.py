import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic(
    api_key = os.environ.get("CLAUDE_API_KEY")
)

conversation_history = []

def main():
    print("Start conversation with claude! Type 'exit' to quit the program.")
    while True:
        create_user_message()
        create_message()

def create_message():
    message = client.messages.create(
        max_tokens=1024,
        messages=conversation_history,
        model="claude-haiku-4-5-20251001"
    )
    response = message.content[0].text
    print("Claude: " + response)
    claude_msg = { "role": "assistant", "content": response}
    conversation_history.append(claude_msg)

def create_user_message():
    msg = input(">> ")
    if msg == "exit":
        quit()
    message_dict = {"role": "user", "content": msg}
    conversation_history.append(message_dict)
    return message_dict

if __name__ == "__main__":
    main()

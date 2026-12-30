import dotenv
import os
from openai import OpenAI


dotenv.load_dotenv()

messages = [{
  "role":"system",
  "content":"""You are a helpful assistant.
  Your name is Yooo_bot.
  Introduce Your self in the first message.
  give short and helpful message"""
}]

llm=OpenAI(
  api_key=os.getenv("GROQ_API_KEY"),
  base_url="https://api.groq.com/openai/v1"
)

def bot(message):
  messages.append({
          "role":"user",
          "content":message
        })
  response = llm.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=messages
  )
  response_text= response.choices[0].message.content

  messages.append({
        "role":"assistant",
        "content":message
        })
  return response_text

def chat():
  while True:
    user_input = input("Ask anything (q to Terminate): ").strip().lower()

    if user_input == "q":
      print("Bye👋")
      break

    bot_answer = bot(user_input)
    print(bot_answer)

def main():
  chat()


if __name__ == "__main__":
  main()
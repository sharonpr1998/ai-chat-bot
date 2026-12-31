import dotenv
import os
from openai import OpenAI
import tiktoken

dotenv.load_dotenv()


class ChatBot:
  def __init__(self):
    self.messages = [{
    "role":"system",
    "content":"""You are a helpful assistant.
    Your name is Yooo_bot.
    Introduce Your self in the first message.
    give short and helpful message"""
  }]

    self.llm=OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
  )

    self.total_tokens = 0
    self.input_tokens = 0
    self.output_tokens = 0


  def bot(self,message):
    self.messages.append({
            "role":"user",
            "content":message
          })
    response = self.llm.chat.completions.create(
      model="openai/gpt-oss-120b",
      messages=self.messages
    )
    response_text= response.choices[0].message.content

    self.messages.append({
          "role":"assistant",
          "content": response_text
          })
    self.total_tokens += response.usage.total_tokens
    self.input_tokens += response.usage.prompt_tokens
    self.output_tokens += response.usage.completion_tokens

    return response_text

  def chat(self):
    encoding=tiktoken.get_encoding("cl100k_base")
    while True:
      user_input = input("Ask anything (q to Terminate): ").strip().lower()

      if user_input == "q":
        print("Bye👋")
        break

      token_count = (len(encoding.encode(user_input)))

      if token_count > 10 :
        print("Your promot is exceeded limit.Try a shorter one please")
        continue

      bot_answer =self.bot(user_input)
      print(bot_answer)

  def report(self):
    for message in self.messages:
      print(message)

    print(f"Consumed token {self.total_tokens}")

    print(f"$ {(self.input_tokens * 0.05 + self.output_tokens * 0.08)/1_000_000}")






def main():
  bot = ChatBot()
  bot.chat()
  bot.report()


if __name__ == "__main__":
  main()
#basic bot without Ai answer
#  def bot(message):
#     answer = 'bot: Hello! How can i help you'
#     return answer
# def main():
#     user_input = input("Ask Something: ")
#     bot_answer = bot(user_input)
#     print(bot_answer)
# if __name__ == "__main__":
#     main()

import dotenv
import os
from openai import OpenAI
import tiktoken #Tokenization — tiktoken Converts text into tokens and counts them

from transformers import AutoTokenizer
import time

dotenv.load_dotenv()

# llm = OpenAI(
#     api_key=os.getenv('GROQ_API_KEY'),
#     base_url = 'https://api.groq.com/openai/v1' #provided by groq to work with groq


# )

# messages = [
#     {'role':'system',
#     'content':'''you are helpful assiatant.
#         your name is imagine_bot which assist as henna artist assistant that help the user to do try on virtual with camera, and many more work.
#         Introduce Yourself in the first message. 
#         give short helpful answers.''',
# }]

# total_tokens = 0

class chatbot:
    def __init__(self):
        
        self.llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url = 'https://api.groq.com/openai/v1' #provided by groq to work with groq


)

        self.messages = [
            {'role':'system',
            'content':'''you are helpful assiatant.
                your name is imagine_bot which assist as henna artist assistant that help the user to do try on virtual with camera, and many more work.
                Introduce Yourself in the first message. 
                give short helpful answers.''',
        }]
        self.total_tokens = 0
        self.input_tokens = 0 
        self.output_tokens = 0

        self.iteration = 0 

    
    def trim_message(self, max_number=4):
        if len(self.messages) < max_number:
            return
        system_messages = [m for m in self.messages if m['role'] == 'system']
        other_messages = [m for m in self.messages if m['role'] != 'system']
        trimmed_messages = other_messages[-max_number:]
        self.messages = [*system_messages, *trimmed_messages]

    def summarize_messages(self):
        if self.iteration % 5 != 0:
            return 
        system_messages = [m for m in self.messages if m['role'] == 'system']
        other_messages = [m for m in self.messages if m['role'] != 'system']

        #summarixing last 5messages instead of triming
        early_messages, last_messages = (other_messages[:5], other_messages[5:])
        response = self.llm.chat.completions.create( # response from model
                    model="openai/gpt-oss-120b",
                    temperature= 0.5,
                    messages = [
                        {'role':'system',
                         'content': 'Summarize these messages concisely, kepping key facts and information'},
                *early_messages
            ]
        )
        summarized_messages={
            'role':'system',
            'content':f'this is a summary of 5 early messages: {response.choices[0].message.content}'
        }

        self.messages = [*system_messages,self.summarize_messages,*last_messages]
        print('Summarized successfully')


    def bot(self,message):
        global total_tokens
        self.messages.append({ #adding history to the model ie memory
            'role':'user',
            'content':message    })
        
        response = self.llm.chat.completions.create( # response from model
            model="openai/gpt-oss-120b",
        # messages=[
        #   {
        #     "role": "user",
        #     "content":message
        #   }
        
        # ]
            messages= self.messages,
            stream = True
        )
        response_text = '' 

        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end = '',flush=True)
                    response_text += delta
                    time.sleep(0.05)

                    
            if chunk.usage:
                #toatal_tokens counting
                self.total_tokens += chunk.usage.total_tokens
                self.input_tokens += chunk.usage.prompt_tokens
                self.output_tokens +=  chunk.usage.completion_tokens
        print()   
    
                            
        self.messages.append({ # adding response of assistant to history
            'role':'assistant',
            'content':response_text
        })

        # self.trim_message()
        self.summarize_messages() 
        return response_text

    


    def chat(self):
        

        # encoding = tiktoken.get_encoding('cl100k_base')  #split token and provide token id 
        model_id = "meta-llama/Llama-3.1-8B"

        tokenizer = AutoTokenizer.from_pretrained(model_id)
        while True:

            self.iteration += 1
            user_input = input("Ask Something:( or type q to end conversation):  ").strip().lower()

            if user_input == 'q':
                print("chat terminated")
                break;
            


            # '''
            # these lines does not work 
            # # print(encoding.encode(user_input))
            # # token_count = print(len(encoding.encode(user_input)))

            # # if (token_count > 10):
            # #     print("your promot exceeding limit,try a shorter ,please.")
            # #     continue'''

            tokens = tokenizer.encode(user_input)

            print(tokens)

            token_count = len(tokens)

            print("Token count:", token_count)

            if token_count > 100:
                print("Your prompt is exceeding the limit. Try a shorter prompt.")
                continue

            bot_answer = self.bot(user_input)
            print(bot_answer)


    def report(self):
        for message in self.messages:
            print(message)
        print(f'consumed tokens : {self.total_tokens}')
        print(f'${(self.input_tokens * 0.5 + self.output_tokens *0.8) / 1_000_000}')
def main():
    bot = chatbot()
    bot.chat()
    bot.report()
    
    
if __name__ == "__main__":
    main()

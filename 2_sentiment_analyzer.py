# #Sentiment Analysis  with LLM
# import dotenv
# import os
# from openai import OpenAI

# dotenv.load_dotenv()

# class Analyzer():
#     def __init__(self):
            
#         self.llm = OpenAI(
#             api_key=os.getenv('GROQ_API_KEY'),
#             base_url = 'https://api.groq.com/openai/v1' #provided by groq to work with groq
    
    
#         )
#         self.messages=[{
#             'role':'system',
#             'content':"""You are a Sentiment Classifier.
#             Classify the sentiment Of text as Positive,Negative or Neutral.
#             Return only the category name."""
#         },
#         {#providing examples to model for sentiment with FEW SHOT Prompt 
#             'role':'user',
#             'content':'I absolutely like your heena work.'
#         },
#         {   
            
#             'role':'assistant',
#             'content':'sentiment : positive'
#         },
#         {   
#             'role':'user',
#             'content':'Your Heena Fades in 2 days '
#         },
#         {   
#              'role':'assistant',
#             'content':'sentiement : negative'
#         },
#         {   'role':'user',
#             'content':'The henna was applied on Tuesday.'
#         },
#         {   'role':'assistant',
#             'content': 'sentiment: neutral'
#         }
#         ]

#     def sentiment_analysis(self,text):
#         response = self.llm.chat.completions.create(
#             model="openai/gpt-oss-120b",
#             temperature = 0.1,
#             messages=[
#                 *self.messages,
#                 {'role':'user','content': text}]
#         )
#         return response.choices[0].message.content

# def main():

#     analyzer = Analyzer()

#     sentiment = analyzer.sentiment_analysis(
#         'Your henna service is good.'
#     )

#     print("Sentiment:", sentiment)

# if __name__ == '__main__':
#         main()

#Sentiment Analysis  without LLM using GENERAL NLI MODEL 
import dotenv
import os
# from openai import OpenAI
from transformers import pipeline

dotenv.load_dotenv()

class Analyzer():
    def __init__(self):
        self.classifier = pipeline('zero-shot-classification','typeform/distilbert-base-uncased-mnli')
        
    def sentiment_analysis(self,text):
       labels = ['cultural','fitness','health']
       result = self.classifier(text,candidate_labels=labels)
       return result

def main():

    analyzer = Analyzer()

    sentiment = analyzer.sentiment_analysis(
        'I absolutely love your bridal mehndi design!'
    )

    print("Sentiment:", sentiment)

if __name__ == '__main__':
        main()
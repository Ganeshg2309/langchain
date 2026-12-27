# from langchain_google_genai import ChatGoogleGenerativeAI
# model=ChatGoogleGenerativeAI(model="gemini-3.5-flash",temperature=0)
# questions=["what is python?","what is java?","what is Operating system?"]
# responses=model.batch(questions)
# for response in responses:
#     print(response.content)

from langchain_google_genai import ChatGoogleGenerativeAI
model=ChatGoogleGenerativeAI(model="gemini-3.8-flash",temperature=0)
questions=["what is llm?","is it worth to learn langchain in 2027?", "from where odd numbers starts?"]

responses=model.batch(questions)
for response in responses:
    print(response.content)
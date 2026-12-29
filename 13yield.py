# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.runnables import chain

# template=ChatPromptTemplate.from_messages([("system","you are usefull assistance"),("human","{question}")])
# model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0.2)

# @chain
# def chatbot(values):
#     prompt=template.invoke(values)
#     for token in model.stream(prompt):
#         yield token

# for part in chatbot.stream({"question":"explain portpolio meaning used in linkedin settings"}):
#     print(part.content,end="",flush=True)

# for part in chatbot.stream({"question":"define focus and consentration that can be understood to 10th grade student"}):
#     print(part.content, end="",flush=True)

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import chain

template=ChatPromptTemplate.from_messages([("system","you are goood AI mentor"),("human","{question}")])
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash",temperature=0.2)

@chain
def chatbot(values):
    prompt=template.invoke(values)
    for token in model.stream(prompt):
        yield token

for part in chatbot.stream({"question":"what are the fundamental of AI five step wise answer that i can understood easily"}):
    print(part.content,end="",flush=True)
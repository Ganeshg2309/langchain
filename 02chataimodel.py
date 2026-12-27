# from langchain_core.messages import HumanMessage
# from langchain_google_genai import ChatGoogleGenerativeAI
# model=ChatGoogleGenerativeAI(model="gemini-3.5-flash")
# prompt=[HumanMessage(content="what is the capital of france?")]
# response=model.invoke(prompt)
# print(response.text)

from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash")
prompt=[HumanMessage(content="what is the capital of India?")]
response=model.invoke(prompt)
print(response.text)
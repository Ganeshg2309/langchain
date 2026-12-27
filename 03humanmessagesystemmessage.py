# from langchain_core.messages import HumanMessage, SystemMessage
# from langchain_google_genai  import ChatGoogleGenerativeAI
# model=ChatGoogleGenerativeAI(model="gemini-3.5-flash")
# system_msg = SystemMessage(content="you are a helpfull assistant that responds with exclamation marks!")
# human_msg=HumanMessage(content="what is the capital of france?")
# response=model.invoke([system_msg,human_msg])
# print(response.text)


from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash",temperature=0)
system_message=SystemMessage(content="you are helpfull assistance")
human_message=HumanMessage(content="five different names of lord Ganesh?")
response=model.invoke([system_message,human_message])
print(response.text)
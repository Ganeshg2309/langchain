# from langchain_google_genai import ChatGoogleGenerativeAI
# model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0)
# for chunck in model.stream("explain large language models"):
#     print(chunck.content, end="",flush=True)
from langchain_google_genai import ChatGoogleGenerativeAI
model=ChatGoogleGenerativeAI(model="gemini-3.8-flash",temperature=0)
for chunk in model.stream("explain llm"):
 print(chunk.text,end="",flush=True)
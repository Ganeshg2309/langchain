from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

template=ChatPromptTemplate.from_messages([("system","you are helpfull assistant"),("human","{question}")])
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash",tempereture=0.1)

chatbot=template|model
# response=chatbot.invoke({"question":"give five line explanation for recursive algorithum"})
# print(response.text)
for chunk in chatbot.stream({"question":"five daily usage english sentences"}):
    print(chunk.text,end="",flush=True)
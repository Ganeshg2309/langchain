from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import chain

 
template=ChatPromptTemplate.from_messages([("system","you are usefull assistance"),("human","{question}")])
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash",temperature=0.2)
@chain
async def chatbot(values):
    prompt=await template.ainvoke(values)
    return await model.ainvoke(prompt)
import asyncio
async def main():

    response=await chatbot.ainvoke({"question":"explain a mazing problem in DSA"})
    print(response.content)
asyncio.run(main())
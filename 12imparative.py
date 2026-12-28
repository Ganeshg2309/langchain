# # from langchain_google_genai import ChatGoogleGenerativeAI
# # from langchain_core.prompts import ChatPromptTemplate

# # from langchain_core.runnables import chain

# # #step 1: create prompt template
# # template=ChatPromptTemplate.from_messages([("system","you are a helpfull assistance"),
# #                                            ("human","{question}")])

# # #create gemini model
# # model=ChatGoogleGenerativeAI(model="gemini-4-hydrogen",temperature=0.9)    

# # #combine componants using @chain , here @chain is a decorature
# # @chain
# # def chatbot(values):
# #     prompt=template.invoke(values)
# #     return model.invoke(prompt)
# # #execute the chatbot
# # response=chatbot.invoke({"question":"what is langchain?"})
# # print(response.content)
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate

# from langchain_core.runnables import chain

# template=ChatPromptTemplate.from_messages([("system","you are a helpfull assistance"),("human","{question}")])
# model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0.9)

# @chain
# def chatbot(values):
#     prompt=template.invoke(values)
#     return model.invoke(prompt)
# response=chatbot.invoke({"question":"what is langgraph?"})
# print(response.content)


from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import chain

template=ChatPromptTemplate.from_messages([("system","you are a usefull assistance"),("human","{question}")])
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

@chain
def chatbot(values):
    prompt=template.invoke(values)
    return model.invoke(prompt)
resposne=chatbot.invoke({"question":"what is the price of being a teacher behind a student in his life?"})
print(response.text)
# from langchain_google_genai import ChatGoogleGenerativeAI
# model=ChatGoogleGenerativeAI(model="gemini-3.5-flash",temperature=0.9)
# response=model.invoke("what is python?")
# print(response.content)


from langchain_google_genai import ChatGoogleGenerativeAI
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash",temperature=0)
response=model.invoke("what is llm?")
print(response.text)

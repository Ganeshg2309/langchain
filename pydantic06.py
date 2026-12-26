
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
class AnswerWithJustification(BaseModel):
    """an answer with justification """
    answer:str=Field(discription="the answer to the user's question")
    justification:str=Field(description="the justification for the answer")
llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0)
structured_llm=llm.with_structured_output(AnswerWithJustification,method="json_schema")
result=structured_llm.invoke("print(ganesh);which programming language is used in this code?")
print(result)
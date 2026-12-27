from pydantic import BaseModel,Field
from langchain_google_genai import ChatGoogleGenerativeAI

class AnswerWithJustification(BaseModel):
    """ An Answer with justification """
    answer : str= Field(description="the answer to the user's question")
    justification : str=Field(description="the justification for the answer")
llm=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite",temperature=0)
structured_llm=llm.with_structured_output(AnswerWithJustification,method="json_schema")
result=structured_llm.invoke("what weighs more,a pound of brics or a pound of feathers")
print(result)

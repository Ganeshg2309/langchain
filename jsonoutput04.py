from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field


class AnswerWithJustification(BaseModel):
    """An answer to the user's question along with justification for the answer."""

    answer: str = Field(description="The answer to the user's question")
    justification: str = Field(
        description="A justification for the answer"
    )


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0)
structured_llm = llm.with_structured_output(AnswerWithJustification)

response = structured_llm.invoke(
    "What weighs more, a pound of bricks or a pound of feathers?"
)
print(response)

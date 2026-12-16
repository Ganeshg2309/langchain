from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
model=ChatGoogleGenerativeAI(model="gemini-3.5-flash")
template=PromptTemplate.from_template("""Answer the question based on the context below.
If the question cannot be answered using the information provided, answer with "I don't know".

Context: {context}

Question: {question}

Answer: """)
chain= template | model
response=chain.invoke({
    "context":"""The recent advancement in NLP are being driven by large Language Models (LLMs).
These models outperform their smaller counterparts and have become invaluable for developers who are creating applications with NLP capabilities.
Developers can tap into these models through Hugging Face's `transformers` library, or by utilizing OpenAI and Cohere's offerings through the `openai` and `cohere` libraries, respectively.""",
    "question": "Which model providers offer LLMs?"
})
print(response.text)